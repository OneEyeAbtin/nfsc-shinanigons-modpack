using System;
using System.IO;
using System.Linq;
using Endscript.Core;
using Endscript.Profiles;

class CheckCounts {
    static void Main() {
        var binDir = @"<SCRATCH_DIR>\BinaryAutoRunner\bin\Release\net9.0-windows";
        Environment.CurrentDirectory = binDir;
        CarbonProfile.MainHashList = Path.Combine(binDir, "mainkeys", "carbon.txt");
        CarbonProfile.CustomHashList = Path.Combine(binDir, "userkeys", "carbon.txt");

        var gameDir = @"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi";
        var profile = BaseProfile.NewProfile("Carbon", gameDir);
        profile.LoadHashList();
        var sdb = profile.AddNew(@"GLOBAL\GLOBALB.LZC");
        sdb.Load();
        foreach (var mgr in sdb.Database.Managers) {
            Console.WriteLine($"  Manager {mgr.Name}: {mgr.Count} items");
        }
    }
}
