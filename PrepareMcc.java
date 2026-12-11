//@category Halo MCC

import java.util.List;
import java.util.Map;

import ghidra.app.script.GhidraScript;

public class PrepareMcc extends GhidraScript {
    @Override
    protected void run() {
        Map<String, String> options = getCurrentAnalysisOptionsAndValues(currentProgram);
        List<String> expensive = new java.util.ArrayList<>(
            List.of("Decompiler Switch Analysis", "Stack", "WindowsResourceReference"));
        if (currentProgram.getDefaultPointerSize() == 8) {
            expensive.addAll(List.of("Call-Fixup Installer", "Function ID",
                "x86 Constant Reference Analyzer", "Windows x86 PE RTTI Analyzer"));
        }
        for (String name : expensive) {
            if (options.containsKey(name)) {
                setAnalysisOption(currentProgram, name, "false");
                println("MCC_ANALYSIS_OPTION " + name + "=false");
            }
        }
    }
}
