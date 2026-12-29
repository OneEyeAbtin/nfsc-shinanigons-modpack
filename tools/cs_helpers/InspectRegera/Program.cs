using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using Endscript.Core;
using Endscript.Profiles;
using Nikki.Support.Shared.Class;

class BuildCyberpunkRoadsPack {
    static void Main() {
        Endscript.Version.Value = new System.Version(2, 9, 0);
        string binDir = @"<BINARY_DIR>";
        CarbonProfile.MainHashList = Path.Combine(binDir, "mainkeys", "carbon.txt");
        CarbonProfile.CustomHashList = Path.Combine(binDir, "userkeys", "carbon.txt");

        string cp = @"<PROJECT_ROOT>\Shinanigons\Shinanigons - Cyberpunk";
        string srcPack = @"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi\TRACKS\TexturePacks\DodiRemastered";
        string dstPack = Path.Combine(cp, @"TRACKS\TexturePacks\CyberpunkRoads");
        Directory.CreateDirectory(dstPack);
        File.Copy(Path.Combine(srcPack, "TEXTURES.BIN"), Path.Combine(dstPack, "TEXTURES.BIN"), true);
        File.Copy(Path.Combine(srcPack, "meta.json"), Path.Combine(dstPack, "meta.json"), true);

        // Remove FLARE_TEXTURE_PAGE and all SKY_NIGHT_* textures from CyberpunkRoads\TEXTURES.BIN
        var launch = new Launch { Directory = cp, Files = new List<string> { @"TRACKS\TexturePacks\CyberpunkRoads\TEXTURES.BIN" }, Game = "Carbon", Usage = "Modder" };
        var prof = new CarbonProfile(cp);
        prof.Load(launch);
        var mgr = prof[0].Database.GetManager("TPKBlocks");
        int removed = 0, kept = 0;
        foreach (TPKBlock tpk in mgr) {
            // Give it a unique TPK name too
            tpk.CollectionName = "CYBERPUNK-ROADS";
            var toRemove = new List<Texture>();
            foreach (Texture t in tpk.Textures) {
                string n = t.CollectionName ?? "";
                if (n.Equals("FLARE_TEXTURE_PAGE", StringComparison.OrdinalIgnoreCase)
                    || n.StartsWith("SKY_", StringComparison.OrdinalIgnoreCase)
                    || n.StartsWith("SFX_TRACKBARRIERNEONARROW", StringComparison.OrdinalIgnoreCase)) {
                    toRemove.Add(t);
                }
            }
            foreach (var r in toRemove) {
                Console.WriteLine($"  Removed from CyberpunkRoads: {r.CollectionName}");
                tpk.Textures.Remove(r);
                removed++;
            }
            kept += tpk.Textures.Count;
        }
        var errs = prof.Save();
        Console.WriteLine($"Built CyberpunkRoads\\TEXTURES.BIN: kept={kept}, removed={removed}, errors={errs?.Length ?? 0}");
        if (errs != null) foreach (var e in errs) Console.WriteLine("  ERR: " + e);
    }
}
