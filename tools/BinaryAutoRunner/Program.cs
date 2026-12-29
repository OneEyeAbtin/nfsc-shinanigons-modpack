using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Runtime.InteropServices;
using Endscript.Commands;
using Endscript.Core;
using Endscript.Profiles;

class Program {
    [DllImport("kernel32.dll", CharSet = CharSet.Unicode, SetLastError = true)]
    static extern bool SetDllDirectory(string lpPathName);

    static int Main(string[] args) {
        if (args.Length < 2) {
            Console.Error.WriteLine("Usage: BinaryAutoRunner <launch.end> <gameDir> [choice1] [choice2] ...");
            return 2;
        }

        string appDir = AppContext.BaseDirectory;
        string launchPath = Path.GetFullPath(args[0]);
        string gameDir = Path.GetFullPath(args[1]);
        var choices = new Queue<string>(args.Skip(2));

        SetDllDirectory(appDir);
        Environment.CurrentDirectory = appDir;

        // Initialize Binary/Endscript globals identically to Binary.exe
        Endscript.Version.Value = new System.Version(2, 9, 0);
        CarbonProfile.MainHashList = Path.Combine(appDir, "mainkeys", "carbon.txt");
        CarbonProfile.CustomHashList = Path.Combine(appDir, "userkeys", "carbon.txt");

        // Also check Nikki.Core.Map or BaseProfile static properties if needed
        Console.WriteLine($"[BinaryAutoRunner] Launch:  {launchPath}");
        Console.WriteLine($"[BinaryAutoRunner] GameDir: {gameDir}");
        Console.WriteLine($"[BinaryAutoRunner] Choices: [{string.Join(", ", choices)}]");

        Launch.Deserialize(launchPath, out Launch launch);
        launch.ThisDir = Path.GetDirectoryName(launchPath);
        launch.Directory = gameDir;
        launch.CheckEndscript();
        launch.CheckFiles();
        launch.LoadLinks();

        var profile = BaseProfile.NewProfile(launch.GameID, launch.Directory);
        profile.LoadHashList();

        var loadErrors = profile.Load(launch);
        if (loadErrors != null && loadErrors.Length > 0) {
            Console.WriteLine($"[Load warnings/errors] ({loadErrors.Length}):");
            foreach (var e in loadErrors) Console.WriteLine("  LOAD: " + e);
        }

        string endPath = Path.IsPathRooted(launch.Endscript)
            ? launch.Endscript
            : Path.Combine(launch.ThisDir, launch.Endscript);

        Console.WriteLine($"[BinaryAutoRunner] Parsing endscript: {endPath}");
        var parser = new EndScriptParser(endPath);
        var commands = parser.Read();
        Console.WriteLine($"[BinaryAutoRunner] Parsed {commands.Length} commands.");

        var manager = new EndScriptManager(profile, commands, endPath);
        manager.CommandChase();

        while (!manager.ProcessScript()) {
            var cmd = manager.CurrentCommand;
            if (cmd is CheckboxCommand cb) {
                var optNames = cb.Options.Select((o, i) => $"{i}:{o.Name}").ToArray();
                Console.WriteLine($"[PROMPT CHECKBOX] \"{cb.Description}\" | Options: [{string.Join(", ", optNames)}]");
                if (choices.Count == 0) {
                    Console.Error.WriteLine("[FATAL] No choice supplied for checkbox prompt! Aborting WITHOUT saving.");
                    return 3;
                }
                string ans = choices.Dequeue();
                int idx = ResolveChoice(cb.Options.Select(o => o.Name).ToArray(), ans, isCheckbox: true);
                if (idx < 0) {
                    Console.Error.WriteLine($"[FATAL] Could not match choice '{ans}' to [{string.Join(", ", optNames)}]. Aborting WITHOUT saving.");
                    return 4;
                }
                cb.Choice = idx;
                Console.WriteLine($"  -> Selected [{idx}] {cb.Options[idx].Name}");
            } else if (cmd is ComboboxCommand combo) {
                var optNames = combo.Options.Select((o, i) => $"{i}:{o.Name}").ToArray();
                Console.WriteLine($"[PROMPT COMBOBOX] \"{combo.Description}\" | Options: [{string.Join(", ", optNames)}]");
                if (choices.Count == 0) {
                    Console.Error.WriteLine("[FATAL] No choice supplied for combobox prompt! Aborting WITHOUT saving.");
                    return 3;
                }
                string ans = choices.Dequeue();
                int idx = ResolveChoice(combo.Options.Select(o => o.Name).ToArray(), ans, isCheckbox: false);
                if (idx < 0) {
                    Console.Error.WriteLine($"[FATAL] Could not match choice '{ans}' to [{string.Join(", ", optNames)}]. Aborting WITHOUT saving.");
                    return 4;
                }
                combo.Choice = idx;
                Console.WriteLine($"  -> Selected [{idx}] {combo.Options[idx].Name}");
            } else {
                Console.Error.WriteLine($"[FATAL] Unexpected pause command: {cmd?.GetType().FullName} ({cmd?.Line})");
                return 5;
            }
        }

        var errs = manager.Errors?.ToList() ?? new List<Endscript.Helpers.EndError>();
        Console.WriteLine($"[BinaryAutoRunner] Execution finished. Errors: {errs.Count}");
        foreach (var err in errs.Take(25)) {
            Console.WriteLine($"  ERR [{err.Filename}:{err.Index}] {err.Line} => {err.Error}");
        }
        if (errs.Count > 25) Console.WriteLine($"  ... ({errs.Count - 25} more errors)");

        if (choices.Count > 0) {
            Console.WriteLine($"[WARN] {choices.Count} unused choice(s) left over: [{string.Join(", ", choices)}]");
        }

        Console.WriteLine("[BinaryAutoRunner] Saving modified game files...");
        var saveErrors = profile.Save();
        if (saveErrors != null && saveErrors.Length > 0) {
            Console.WriteLine($"[Save errors] ({saveErrors.Length}):");
            foreach (var e in saveErrors) Console.WriteLine("  SAVE: " + e);
            return 6;
        }
        profile.SaveHashList();
        Console.WriteLine("[BinaryAutoRunner] SUCCESS!");
        return 0;
    }

    static int ResolveChoice(string[] options, string ans, bool isCheckbox) {
        if (int.TryParse(ans, out int idx) && idx >= 0 && idx < options.Length) return idx;
        string norm = ans.Trim().ToLowerInvariant();
        if (isCheckbox) {
            if (norm is "yes" or "true" or "on" or "check" or "checked") norm = "enabled";
            if (norm is "no" or "false" or "off" or "uncheck" or "unchecked") norm = "disabled";
        }
        for (int i = 0; i < options.Length; i++) {
            if (options[i].Trim().ToLowerInvariant() == norm) return i;
        }
        for (int i = 0; i < options.Length; i++) {
            if (options[i].ToLowerInvariant().Contains(norm)) return i;
        }
        return -1;
    }
}
