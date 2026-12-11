//@category Halo MCC

import java.io.BufferedWriter;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.Comparator;
import java.util.List;

import ghidra.app.decompiler.*;
import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.*;

public class TraceMcc extends GhidraScript {
    @Override
    protected void run() throws Exception {
        String[] args = getScriptArgs();
        Path output = Paths.get(args[0]);
        Function function = getFunctionAt(toAddr(args[1]));
        if (function == null && args.length > 2 && args[2].equals("seed")) {
            disassemble(toAddr(args[1]));
            function = createFunction(toAddr(args[1]), null);
        }
        if (function == null) {
            throw new IllegalArgumentException("No Ghidra function at " + args[1]);
        }
        DecompInterface engine = new DecompInterface();
        engine.toggleSyntaxTree(false);
        try (BufferedWriter writer = Files.newBufferedWriter(output, StandardCharsets.UTF_8)) {
            writer.write(currentProgram.getName() + " " + function.getEntryPoint() + " "
                + function.getName(true) + "\n\n");
            writer.write("Direct calling functions\n");
            writeNames(writer, function.getCallingFunctions(monitor).stream()
                .sorted(Comparator.comparing(Function::getEntryPoint)).toList());
            writer.write("\nDirect called functions\n");
            writeNames(writer, function.getCalledFunctions(monitor).stream()
                .sorted(Comparator.comparing(Function::getEntryPoint)).toList());
            writer.write("\nDisassembly\n");
            for (Instruction instruction : currentProgram.getListing().getInstructions(function.getBody(), true)) {
                writer.write(instruction.getAddress() + "\t" + instruction + "\n");
            }
            writer.flush();
            if (!engine.openProgram(currentProgram)) {
                writer.write("\nDecompiler: " + engine.getLastMessage() + "\n");
                return;
            }
            DecompileResults result = engine.decompileFunction(function, 90, monitor);
            DecompiledFunction code = result.getDecompiledFunction();
            if (code != null) {
                writer.write("\nPseudocode\n");
                writer.write(code.getC());
            } else {
                writer.write("\nDecompiler: " + result.getErrorMessage() + "\n");
            }
        } finally {
            engine.dispose();
        }
    }

    private void writeNames(BufferedWriter writer, List<Function> functions) throws Exception {
        for (Function function : functions) {
            writer.write(function.getEntryPoint() + "\t" + function.getName(true) + "\n");
        }
    }
}
