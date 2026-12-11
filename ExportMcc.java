//@category Halo MCC

import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;
import java.util.regex.Pattern;

import ghidra.app.decompiler.*;
import ghidra.app.decompiler.parallel.*;
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.data.StringDataInstance;
import ghidra.program.model.listing.*;
import ghidra.program.model.symbol.Reference;
import ghidra.program.model.symbol.ReferenceIterator;
import ghidra.program.util.DefinedDataIterator;
import ghidra.util.task.TaskMonitor;

public class ExportMcc extends GhidraScript {
    private static final int FUNCTIONS_PER_FILE = 1000;
    private static final Pattern WORKFLOW = Pattern.compile(
        "(?i)(?:build[-_]cache|import[-_]structure|tag[-_ ](?:load|save|reload|group|reference|dependency|play|test)|"
        + "load[-_ ](?:scenario|map)|cache[-_ ]file|assertion failed|managedblam|foundation\\.exe|"
        + "megaloedit|sapien(?:_play)?\\.exe|guerilla(?:_play)?\\.exe|tool(?:_fast)?\\.exe|"
        + "game_start|game_save|scenario_load|scenario_path|verify[-_]tags|validate[-_]tags|"
        + "^map_name$|^game_variant$|^init\\.txt$)"
    );

    @Override
    protected void run() throws Exception {
        Path destination = Paths.get(getScriptArgs()[0]);
        Files.createDirectories(destination);
        writeWorkflowStrings(destination);
        exportFunctions(destination);
    }

    private void writeWorkflowStrings(Path destination) throws IOException {
        Listing listing = currentProgram.getListing();
        try (BufferedWriter writer = open(destination.resolve("workflow-strings.tsv"))) {
            writer.write("address\tstring\treference_address\treferencing_function\n");
            for (Data data : DefinedDataIterator.byDataInstance(currentProgram, StringDataInstance::isString)) {
                String value = StringDataInstance.getStringDataInstance(data).getStringValue();
                if (value == null || value.length() > 1024 || !WORKFLOW.matcher(value).find()) {
                    continue;
                }
                Address address = data.getAddress();
                ReferenceIterator refs = currentProgram.getReferenceManager().getReferencesTo(address);
                String prefix = address + "\t" + field(value) + "\t";
                if (!refs.hasNext()) {
                    writer.write(prefix + "\t\n");
                }
                for (Reference ref : refs) {
                    Function owner = listing.getFunctionContaining(ref.getFromAddress());
                    writer.write(prefix + ref.getFromAddress() + "\t"
                        + (owner == null ? "" : field(owner.getName(true))) + "\n");
                }
            }
        }
    }

    private void exportFunctions(Path destination) throws Exception {
        Path sources = destination.resolve("pseudocode");
        Files.createDirectories(sources);
        DecompilerCallback<RecoveredFunction> callback = new DecompilerCallback<>(currentProgram,
            decompiler -> decompiler.toggleSyntaxTree(false)) {
            @Override
            public RecoveredFunction process(DecompileResults result, TaskMonitor taskMonitor) {
                DecompiledFunction decompiled = result.getDecompiledFunction();
                return new RecoveredFunction(result.getFunction(),
                    decompiled == null ? null : decompiled.getC(), result.getErrorMessage());
            }
        };
        callback.setTimeout(10);
        ChunkingParallelDecompiler<RecoveredFunction> decompiler =
            ParallelDecompiler.createChunkingParallelDecompiler(callback, monitor);
        int total = 0, recovered = 0, failed = 0;
        try (BufferedWriter index = open(destination.resolve("functions.tsv"))) {
            index.write("address\tname\tfile\tstatus\tdetail\n");
            FunctionIterator functions = currentProgram.getListing().getFunctions(true);
            while (functions.hasNext()) {
                monitor.checkCancelled();
                String filename = String.format(Locale.ROOT, "functions-%04d.c", total / FUNCTIONS_PER_FILE + 1);
                List<Function> batch = new ArrayList<>(FUNCTIONS_PER_FILE);
                while (functions.hasNext() && batch.size() < FUNCTIONS_PER_FILE) {
                    batch.add(functions.next());
                }
                List<RecoveredFunction> results = decompiler.decompileFunctions(batch);
                if (results.size() != batch.size()) {
                    throw new IOException("Incomplete decompiler batch for " + filename);
                }
                results.sort(Comparator.comparing(result -> result.function().getEntryPoint()));
                try (BufferedWriter source = open(sources.resolve(filename))) {
                    source.write("/* Ghidra decompiler pseudocode for " + currentProgram.getName()
                        + ". Intended for inspection. See functions.tsv for coverage. */\n");
                    for (RecoveredFunction result : results) {
                        Function function = result.function();
                        String name = function.getName(true);
                        String prefix = function.getEntryPoint() + "\t" + field(name)
                            + "\tpseudocode/" + filename + "\t";
                        if (result.code() == null) {
                            failed++;
                            index.write(prefix + "failed\t" + field(result.detail()) + "\n");
                        } else {
                            recovered++;
                            source.write("\n/* " + function.getEntryPoint() + " "
                                + name.replace("*/", "* /") + " */\n");
                            source.write(result.code());
                            index.write(prefix + "exported\t" + field(result.detail()) + "\n");
                        }
                    }
                }
                total += results.size();
                index.flush();
                println("MCC_EXPORT_PROGRESS " + currentProgram.getName() + " " + total);
            }
        } finally {
            decompiler.dispose();
            callback.dispose();
        }
        Files.writeString(destination.resolve("export-summary.tsv"),
            "functions\texported\tfailed\n" + total + "\t" + recovered + "\t" + failed + "\n",
            StandardCharsets.UTF_8);
        println("MCC_EXPORT_COMPLETE " + total + " " + recovered + " " + failed);
    }

    private record RecoveredFunction(Function function, String code, String detail) {}

    private static BufferedWriter open(Path path) throws IOException {
        return Files.newBufferedWriter(path, StandardCharsets.UTF_8);
    }

    private static String field(String value) {
        return value == null ? "" : value.replace('\t', ' ').replace('\n', ' ').replace('\r', ' ');
    }
}
