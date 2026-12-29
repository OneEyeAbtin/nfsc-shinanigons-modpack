using System;
using System.IO;
using System.Linq;
using System.Reflection;
using Attribulator.ModScript.API;
using Attribulator.Plugins.ModScript;
using Attribulator.Plugins.SpeedProfiles;
using VaultLib.Core.DB;
using VaultLib.Core.Hashing;

class Program {
    static int Main(string[] args) {
        if (args.Length < 2) {
            Console.Error.WriteLine("Usage: OgviAutoRunner <flat.nfsms> <globalDir> [--allow-errors]");
            return 2;
        }

        string scriptPath = Path.GetFullPath(args[0]);
        string globalDir = Path.GetFullPath(args[1]);
        bool allowErrors = args.Any(a => a.Equals("--allow-errors", StringComparison.OrdinalIgnoreCase));

        string spRes = @"<OGVI_DIR>\plugins\Attribulator.Plugins.SpeedProfiles\Resources";
        HashManager.LoadDictionary(Path.Combine(spRes, "hashes.txt"));
        if (File.Exists(Path.Combine(spRes, "UserHashes.txt")))
            HashManager.LoadDictionary(Path.Combine(spRes, "UserHashes.txt"));

        new VaultLib.Support.Carbon.ModuleDef().Load();

        var profile = new CarbonProfile();
        var db = new Database(new DatabaseOptions(profile.GetGameId(), profile.GetDatabaseType()));
        Console.WriteLine($"[OgviAutoRunner] Loading Carbon DB from: {globalDir}");
        var loadedFiles = profile.LoadFiles(db, globalDir).ToList();
        db.CompleteLoad();
        Console.WriteLine($"[OgviAutoRunner] Loaded {loadedFiles.Count} files: {string.Join(", ", loadedFiles.Select(f => f.Name))}");

        var helper = new DatabaseHelper(db, loadedFiles);

        var svc = new ModScriptService();
        var plugin = new ModScriptPlugin(svc);
        plugin.Init();

        var lines = File.ReadAllLines(scriptPath);
        Console.WriteLine($"[OgviAutoRunner] Executing {lines.Length} lines from {scriptPath} ...");

        int ok = 0, errs = 0;
        var errSamples = new System.Collections.Generic.List<string>();
        long lineNum = 0;
        foreach (var raw in lines) {
            lineNum++;
            var s = raw.Trim();
            if (string.IsNullOrEmpty(s) || s.StartsWith("#") || s.StartsWith("//")) continue;
            try {
                var cmd = svc.ParseCommand(s, lineNum);
                cmd.Execute(helper);
                ok++;
            } catch (Exception ex) {
                errs++;
                if (errSamples.Count < 25)
                    errSamples.Add($"L{lineNum} [{s}] => {ex.GetType().Name}: {ex.Message}");
                if (!allowErrors && errs >= 25) {
                    Console.Error.WriteLine("[OgviAutoRunner] Stopping early (>25 errors, --allow-errors not set).");
                    break;
                }
            }
        }

        Console.WriteLine($"[OgviAutoRunner] Executed: ok={ok}, errors={errs}");
        foreach (var e in errSamples) Console.WriteLine("  ERR: " + e);

        if (errs > 0 && !allowErrors) {
            Console.Error.WriteLine("[OgviAutoRunner] Aborting WITHOUT saving because errors > 0.");
            return 1;
        }

        Console.WriteLine($"[OgviAutoRunner] Saving Carbon DB to: {globalDir}");
        profile.SaveFiles(db, globalDir, loadedFiles);
        string mainSub = Path.Combine(globalDir, "main");
        if (Directory.Exists(mainSub)) {
            foreach (var f in Directory.GetFiles(mainSub)) {
                string fn = Path.GetFileName(f);
                // Preserve original casing if file already exists in globalDir (e.g. FE_ATTRIB.bin)
                string existing = Directory.GetFiles(globalDir).FirstOrDefault(x => Path.GetFileName(x).Equals(fn, StringComparison.OrdinalIgnoreCase));
                string dest = existing ?? Path.Combine(globalDir, fn);
                File.Copy(f, dest, true);
                File.Delete(f);
            }
            Directory.Delete(mainSub, true);
            Console.WriteLine($"[OgviAutoRunner] Promoted saved VLT files from main\\ -> {globalDir}");
        }
        Console.WriteLine("[OgviAutoRunner] SUCCESS!");
        return 0;
    }
}

