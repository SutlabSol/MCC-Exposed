//@category Halo MCC

import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

import ghidra.app.decompiler.*;
import ghidra.app.decompiler.parallel.*;
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.listing.*;
import ghidra.util.task.TaskMonitor;

public class RetryFailedMcc extends GhidraScript {
    private static String normalizeAddrKey(String hex) {
        if (hex == null) {
            return "";
        }
        String s = hex.trim().toLowerCase(Locale.ROOT);
        if (s.startsWith("0x")) {
            s = s.substring(2);
        }
        int i = 0;
        while (i < s.length() - 1 && s.charAt(i) == '0') {
            i++;
        }
        return s.substring(i);
    }

    private static Set<String> parseAddrSet(String csv) {
        Set<String> out = new LinkedHashSet<>();
        if (csv == null || csv.isBlank() || csv.equalsIgnoreCase("NONE") || csv.equalsIgnoreCase("ALL")) {
            return out;
        }
        for (String part : csv.split(",")) {
            String k = normalizeAddrKey(part);
            if (!k.isEmpty()) {
                out.add(k);
            }
        }
        return out;
    }

    private static String field(String value) {
        return value == null ? "" : value.replace('\t', ' ').replace('\n', ' ').replace('\r', ' ');
    }

    @Override
    protected void run() throws Exception {
        String[] args = getScriptArgs();
        if (args.length < 4) {
            throw new IllegalArgumentException(
                "Args: <functions_tsv> <output_dir> <timeout_sec> <max_payload_mb> [seed|noseed] [trace_csv] [only_csv]"
            );
        }

        Path functionsTsv = Paths.get(args[0]);
        Path outputDir = Paths.get(args[1]);
        int timeoutSec = Integer.parseInt(args[2]);
        int maxPayloadMb = Integer.parseInt(args[3]);
        boolean seedMode = args.length > 4 && args[4].equalsIgnoreCase("seed");
        String traceArg = args.length > 5 ? args[5] : "NONE";
        boolean traceAllStillFailed = traceArg.equalsIgnoreCase("ALL_STILL_FAILED");
        Set<String> traceAddrs = parseAddrSet(traceAllStillFailed ? "" : traceArg);
        String onlyArg = args.length > 6 ? args[6] : "ALL";
        Set<String> onlyAddrs = parseAddrSet(onlyArg);

        Files.createDirectories(outputDir);
        Path pseudoDir = outputDir.resolve("pseudocode");
        Files.createDirectories(pseudoDir);
        Path tracesDir = outputDir.resolve("traces");

        List<String[]> failedRows = new ArrayList<>();
        try (BufferedReader reader = Files.newBufferedReader(functionsTsv, StandardCharsets.UTF_8)) {
            reader.readLine(); // header
            String line;
            while ((line = reader.readLine()) != null) {
                String[] parts = line.split("\t", -1);
                if (parts.length < 4) {
                    continue;
                }
                if (!parts[3].trim().equalsIgnoreCase("failed")) {
                    continue;
                }
                String key = normalizeAddrKey(parts[0]);
                if (!onlyAddrs.isEmpty() && !onlyAddrs.contains(key)) {
                    continue;
                }
                failedRows.add(parts);
            }
        }

        List<Function> batch = new ArrayList<>();
        Map<String, String> oldDetails = new LinkedHashMap<>();
        Map<String, String> origAddresses = new LinkedHashMap<>();
        List<String[]> missingResults = new ArrayList<>();

        for (String[] parts : failedRows) {
            String rawAddr = parts[0].trim();
            String rowName = parts[1].trim();
            String oldDetail = parts.length > 4 ? parts[4].trim() : "";
            Address addr = toAddr(rawAddr);
            Function fn = getFunctionAt(addr);
            if (fn == null && seedMode) {
                try {
                    disassemble(addr);
                    fn = createFunction(addr, null);
                } catch (Exception ignored) {
                    fn = getFunctionAt(addr);
                }
            }
            if (fn == null) {
                missingResults.add(new String[] { rawAddr, rowName, oldDetail, "failed", "No Ghidra function at address", "0", "" });
                continue;
            }
            String k = normalizeAddrKey(fn.getEntryPoint().toString());
            oldDetails.put(k, oldDetail);
            origAddresses.put(k, rawAddr);
            batch.add(fn);
        }

        List<RetryOutcome> outcomes = new ArrayList<>();
        if (!batch.isEmpty()) {
            DecompilerCallback<RetryOutcome> callback = new DecompilerCallback<>(
                currentProgram,
                decompiler -> {
                    DecompileOptions opts = new DecompileOptions();
                    opts.setMaxPayloadMBytes(maxPayloadMb);
                    decompiler.setOptions(opts);
                    decompiler.toggleSyntaxTree(false);
                }
            ) {
                @Override
                public RetryOutcome process(DecompileResults result, TaskMonitor taskMonitor) {
                    long startNs = System.nanoTime();
                    DecompiledFunction df = result.getDecompiledFunction();
                    String code = df == null ? null : df.getC();
                    long elapsedMs = Math.max(0L, (System.nanoTime() - startNs) / 1_000_000L);
                    return new RetryOutcome(result.getFunction(), code, result.getErrorMessage(), elapsedMs);
                }
            };
            callback.setTimeout(timeoutSec);
            ChunkingParallelDecompiler<RetryOutcome> decompiler =
                ParallelDecompiler.createChunkingParallelDecompiler(callback, monitor);
            try {
                List<RetryOutcome> list = decompiler.decompileFunctions(batch);
                outcomes.addAll(list);
            } finally {
                decompiler.dispose();
                callback.dispose();
            }
        }

        outcomes.sort(Comparator.comparing(o -> o.function().getEntryPoint()));

        int attempted = missingResults.size() + outcomes.size();
        int recovered = 0;
        int stillFailed = missingResults.size();

        Path recoveredCPath = pseudoDir.resolve("functions-recovered.c");
        try (
            BufferedWriter tsvOut = Files.newBufferedWriter(outputDir.resolve("retry-results.tsv"), StandardCharsets.UTF_8);
            BufferedWriter cOut = Files.newBufferedWriter(recoveredCPath, StandardCharsets.UTF_8)
        ) {
            tsvOut.write("address\tname\told_detail\tnew_status\tnew_detail\telapsed_ms\tfile\n");
            cOut.write("/* Extended-timeout recovered pseudocode for " + currentProgram.getName() + " */\n");

            for (String[] m : missingResults) {
                tsvOut.write(String.join("\t", m) + "\n");
            }

            for (RetryOutcome o : outcomes) {
                Function fn = o.function();
                String entryStr = fn.getEntryPoint().toString();
                String k = normalizeAddrKey(entryStr);
                String origAddr = origAddresses.getOrDefault(k, entryStr);
                String name = fn.getName(true);
                String oldDetail = oldDetails.getOrDefault(k, "");

                boolean ok = o.code() != null && !o.code().isBlank();
                if (ok) {
                    recovered++;
                    cOut.write("\n/* " + entryStr + " " + name.replace("*/", "* /") + " */\n");
                    cOut.write(o.code());
                    if (!o.code().endsWith("\n")) {
                        cOut.write("\n");
                    }
                    tsvOut.write(
                        field(origAddr) + "\t" + field(name) + "\t" + field(oldDetail)
                            + "\texported\trecovered (timeout=" + timeoutSec + "s, payload=" + maxPayloadMb + "MB)\t"
                            + o.elapsedMs() + "\tpseudocode/functions-recovered.c\n"
                    );
                } else {
                    stillFailed++;
                    String err = (o.detail() == null || o.detail().isBlank()) ? "Decompiler timeout/failure" : o.detail();
                    tsvOut.write(
                        field(origAddr) + "\t" + field(name) + "\t" + field(oldDetail)
                            + "\tfailed\t" + field(err) + "\t" + o.elapsedMs() + "\t\n"
                    );
                }

                boolean wantsTrace = traceAddrs.contains(k) || (traceAllStillFailed && !ok);
                if (wantsTrace) {
                    Files.createDirectories(tracesDir);
                    writeTraceFile(tracesDir.resolve(origAddr + ".txt"), fn, o.code(), o.detail());
                }
            }
        }

        println("MCC_RETRY_COMPLETE " + currentProgram.getName() + " " + attempted + " " + recovered + " " + stillFailed);
    }

    private void writeTraceFile(Path outPath, Function function, String code, String errorDetail) throws Exception {
        try (BufferedWriter writer = Files.newBufferedWriter(outPath, StandardCharsets.UTF_8)) {
            writer.write(currentProgram.getName() + " " + function.getEntryPoint() + " " + function.getName(true) + "\n\n");
            writer.write("Direct calling functions\n");
            List<Function> callers = function.getCallingFunctions(monitor).stream()
                .sorted(Comparator.comparing(Function::getEntryPoint)).toList();
            for (Function f : callers) {
                writer.write(f.getEntryPoint() + "\t" + f.getName(true) + "\n");
            }
            writer.write("\nDirect called functions\n");
            List<Function> callees = function.getCalledFunctions(monitor).stream()
                .sorted(Comparator.comparing(Function::getEntryPoint)).toList();
            for (Function f : callees) {
                writer.write(f.getEntryPoint() + "\t" + f.getName(true) + "\n");
            }
            writer.write("\nDisassembly (capped at 12000 instructions)\n");
            int insnCount = 0;
            for (Instruction insn : currentProgram.getListing().getInstructions(function.getBody(), true)) {
                writer.write(insn.getAddress() + "\t" + insn + "\n");
                insnCount++;
                if (insnCount >= 12000) {
                    writer.write("... [truncated after 12000 instructions]\n");
                    break;
                }
            }
            if (code != null && !code.isBlank()) {
                writer.write("\nPseudocode\n");
                writer.write(code);
            } else {
                writer.write("\nDecompiler: " + (errorDetail == null ? "Failed / Timeout" : errorDetail) + "\n");
            }
        }
    }

    private record RetryOutcome(Function function, String code, String detail, long elapsedMs) {}
}
