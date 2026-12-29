using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using Attribulator.Plugins.SpeedProfiles;
using VaultLib.Core.DB;
using VaultLib.Core.Data;
using VaultLib.Core.Hashing;

class CheckReduxCarTableOverflow {
    static IEnumerable<VltCollection> Walk(VltCollection root) {
        yield return root;
        foreach (var ch in root.Children)
            foreach (var sub in Walk(ch)) yield return sub;
    }

    static void Main() {
        string spRes = @"<OGVI_DIR>\plugins\Attribulator.Plugins.SpeedProfiles\Resources";
        HashManager.LoadDictionary(Path.Combine(spRes, "hashes.txt"));
        if (File.Exists(Path.Combine(spRes, "UserHashes.txt")))
            HashManager.LoadDictionary(Path.Combine(spRes, "UserHashes.txt"));
        new VaultLib.Support.Carbon.ModuleDef().Load();

        var db = new Database(new DatabaseOptions("CARBON", DatabaseType.X86Database));
        new CarbonProfile().LoadFiles(db, @"<PROJECT_ROOT>\Shinanigons\Shinanigons - Redux\GLOBAL");
        db.CompleteLoad();

        var veh = db.RowManager.FindCollectionByName("frontend", "vehicles");
        var uncust = db.RowManager.FindCollectionByName("frontend", "uncustomizable");
        var feVehLeaves = Walk(veh).Where(c => c.Children.Count == 0).ToList();
        var feUncustLeaves = uncust != null ? Walk(uncust).Where(c => c.Children.Count == 0).ToList() : new List<VltCollection>();
        Console.WriteLine($"frontend/vehicles leaves = {feVehLeaves.Count}");
        Console.WriteLine($"frontend/uncustomizable leaves = {feUncustLeaves.Count}");
        if (uncust != null)
            foreach (var ch in uncust.Children)
                Console.WriteLine($"  uncust/{ch.Name}: children={ch.Children.Count}");
        Console.WriteLine($"Redux PresetRides = 125 => Total CarTable slots needed = {feVehLeaves.Count + feUncustLeaves.Count + 125} / 200!");
        Console.WriteLine($"  Without uncustomizable: {feVehLeaves.Count + 125} / 200");
    }
}
