using System;
using System.IO;
using Endscript.Core;
using Endscript.Profiles;
using Nikki.Support.Carbon.Class;

class CheckTwCount {
    static void Main() {
        var binDir = @"<SCRATCH_DIR>\BinaryAutoRunner\bin\Release\net9.0-windows";
        Environment.CurrentDirectory = binDir;
        CarbonProfile.MainHashList = Path.Combine(binDir, "mainkeys", "carbon.txt");
        CarbonProfile.CustomHashList = Path.Combine(binDir, "userkeys", "carbon.txt");
        var p = BaseProfile.NewProfile("Carbon", @"<PROJECT_ROOT>\Shinanigons\Shinanigons - Cyberpunk");
        p.LoadHashList();
        var s = p.AddNew(@"TRACKS\TexturePacks\Cyberdized\TEXTURES.BIN"); s.Load();
        var tpks = s.Database.GetManager("TPKBlocks");
        int total = 0;
        for (int i = 0; i < tpks.Count; i++) {
            var t = (TPKBlock)tpks[i];
            total += t.Textures.Count;
            Console.WriteLine($"Cyberdized TPK {i}: {t.CollectionName} count={t.Textures.Count}");
        }
        Console.WriteLine($"Cyberdized total textures={total} (meta.json only had ~50 animated pairs!)");
    }
}
