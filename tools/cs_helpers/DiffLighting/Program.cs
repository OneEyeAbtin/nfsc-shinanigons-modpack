using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using Attribulator.ModScript.API;
using Attribulator.Plugins.SpeedProfiles;
using VaultLib.Core.Data;
using VaultLib.Core.DB;
using VaultLib.Core.Hashing;
using VaultLib.Core.Types;

class CheckUnlockChildren {
    static void CollectAll(VltCollection col, List<VltCollection> list) {
        list.Add(col);
        foreach (var ch in col.Children) CollectAll(ch, list);
    }
    static void Main() {
        string spRes = @"<OGVI_DIR>\plugins\Attribulator.Plugins.SpeedProfiles\Resources";
        HashManager.LoadDictionary(Path.Combine(spRes, "hashes.txt"));
        if (File.Exists(Path.Combine(spRes, "UserHashes.txt")))
            HashManager.LoadDictionary(Path.Combine(spRes, "UserHashes.txt"));
        new VaultLib.Support.Carbon.ModuleDef().Load();

        var p = new CarbonProfile();
        var db = new Database(new DatabaseOptions(p.GetGameId(), p.GetDatabaseType()));
        var files = p.LoadFiles(db, @"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi\GLOBAL").ToList();
        db.CompleteLoad();
        var h = new DatabaseHelper(db, files);
        var all = new List<VltCollection>();
        foreach (var lf in files) foreach (var v in lf.Vaults) foreach (var c in h.GetCollectionsInVault(v)) CollectAll(c, all);

        var cu = all.First(c => c.Class.Name == "gameplay" && c.Name == "rewards/car_unlocks");
        var arr = cu.GetRawValue("Children") as VLTArrayType;
        Console.WriteLine($"rewards/car_unlocks Children.Count = {arr.Items.Count}");
        for (int i = Math.Max(0, arr.Items.Count - 12); i < arr.Items.Count; i++)
            Console.WriteLine($"  [{i}] = {arr.Items[i]}");
    }
}
