using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using Endscript.Core;
using Endscript.Profiles;
using Nikki.Support.Carbon.Class;

class StripFinal3ConflictsFromReduxDodiTex {
    static readonly string BinDir = @"<SCRATCH_DIR>\BinaryAutoRunner\bin\Release\net9.0-windows";
    static readonly string RdxDir = @"<PROJECT_ROOT>\Shinanigons\Shinanigons - Redux";
    static readonly HashSet<string> Strip = new HashSet<string>(StringComparer.OrdinalIgnoreCase) {
        "EMITTER_SYSTEM_TEXTURE_PAGE",
        "SFX_TRACKBARRIERNEONARROW_01_D",
        "SFX_TRACKBARRIERNEONARROW_SOLID_01_D"
    };

    static void Main() {
        Environment.CurrentDirectory = BinDir;
        CarbonProfile.MainHashList = Path.Combine(BinDir, "mainkeys", "carbon.txt");
        CarbonProfile.CustomHashList = Path.Combine(BinDir, "userkeys", "carbon.txt");
        var p = BaseProfile.NewProfile("Carbon", RdxDir);
        p.LoadHashList();

        var f = p.AddNew(@"TRACKS\TexturePacks\DodiRemastered\TEXTURES.BIN"); f.Load();
        var tpk = (TPKBlock)f.Database.GetManager("TPKBlocks")[0];
        int before = tpk.Textures.Count;
        var rem = tpk.Textures.Where(t => Strip.Contains(t.CollectionName)).Select(t => t.CollectionName).ToList();
        foreach (var r in rem) tpk.Textures.Remove(tpk.Textures.First(t => t.CollectionName == r));
        f.Save();

        var pv = BaseProfile.NewProfile("Carbon", RdxDir); pv.LoadHashList();
        var fv = pv.AddNew(@"TRACKS\TexturePacks\DodiRemastered\TEXTURES.BIN"); fv.Load();
        var tv = (TPKBlock)fv.Database.GetManager("TPKBlocks")[0];
        Console.WriteLine($"[DodiRemastered] {before} -> {tv.Textures.Count} textures (stripped {rem.Count}: {string.Join(", ", rem)})");
    }
}
