using System;
using System.IO;
using System.Linq;
using Nikki.Core;
using Nikki.Support.Carbon;
using Nikki.Support.Carbon.Class;
using Nikki.Support.Shared.Class;
using Attribulator.API.Data;
using Attribulator.Plugins.Speed;
using VaultLib.Core;
using VaultLib.Core.DB;
using VaultLib.Core.Data;

// 1. Inspect finilized\CARS\R8\GEOMETRY.BIN & TEXTURES.BIN
Console.WriteLine("=== 1. Inspecting finilized CARS\\R8 ===");
var finDir = @"<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered";
var gm = new Datamap();
var db = new CarbonDB();
db.Load(new Options(@"CARS\R8\GEOMETRY.BIN", finDir));
foreach (var mgr in db.Managers) {
    if (mgr.Count > 0) Console.WriteLine($"  GEO Mgr: {mgr.Name} Count={mgr.Count}");
    if (mgr.Name == "SolidLists") {
        foreach (SolidList sl in mgr) {
            Console.WriteLine($"    SolidList: {sl.CollectionName} Solids={sl.Solids.Count}");
            foreach (var s in sl.Solids.Take(15)) Console.WriteLine($"      Solid: {s.Name}");
        }
    }
}
var dbTex = new CarbonDB();
dbTex.Load(new Options(@"CARS\R8\TEXTURES.BIN", finDir));
foreach (var mgr in dbTex.Managers) {
    if (mgr.Count > 0) Console.WriteLine($"  TEX Mgr: {mgr.Name} Count={mgr.Count}");
    if (mgr.Name == "TPKBlocks") {
        foreach (TPKBlock tpk in mgr) {
            Console.WriteLine($"    TPK: {tpk.CollectionName} Tex={tpk.Textures.Count}");
            foreach (var t in tpk.Textures.Take(15)) Console.WriteLine($"      Tex: {t.Name}");
        }
    }
}

// 2. Inspect finilized GLOBALB.LZC R8 CarTypeInfo & DBModelParts
var dbGlob = new CarbonDB();
dbGlob.Load(new Options(@"GLOBAL\GLOBALB.LZC", finDir));
var ctiMgr = dbGlob.GetManager("CarTypeInfos");
var r8Cti = ctiMgr.Find("R8") as CarTypeInfo;
if (r8Cti != null) {
    Console.WriteLine($"  finilized R8 CTI: Name={r8Cti.CollectionName} Base={r8Cti.BaseModelName} Geo={r8Cti.GeometryFilename} Mfr={r8Cti.ManufacturerName} Paint={r8Cti.DefaultBasePaint} Usage={r8Cti.UsageType} Mem={r8Cti.MemoryType}");
}
var dmpMgr = dbGlob.GetManager("DBModelParts");
var r8Dmp = dmpMgr.Find("R8");
Console.WriteLine($"  finilized R8 DBModelParts found: {r8Dmp != null}");

// 3. Inspect Dodi VLT for garage/carlimit/slots
Console.WriteLine("\n=== 2. Inspecting Dodi VLT for garage/slot/limit ===");
var dodiDir = @"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi";
var game = new CarbonGame();
var vdb = new Database(new DatabaseOptions(game.GameId, DatabaseType.X86Database));
var storage = new BinFileStorage(Path.Combine(dodiDir, "GLOBAL"), vdb);
storage.Load();
foreach (var cls in vdb.Classes) {
    foreach (var col in cls.GetCollections()) {
        if (col.Name.Contains("garage", StringComparison.OrdinalIgnoreCase) || col.Name.Contains("career", StringComparison.OrdinalIgnoreCase) || col.Name.Contains("global", StringComparison.OrdinalIgnoreCase) || col.Name.Contains("limit", StringComparison.OrdinalIgnoreCase)) {
            Console.WriteLine($"  VLT Col: {cls.Name}/{col.Name}");
        }
        foreach (var kv in col.GetData()) {
            if (kv.Key.Contains("garage", StringComparison.OrdinalIgnoreCase) || kv.Key.Contains("max_cars", StringComparison.OrdinalIgnoreCase) || kv.Key.Contains("car_limit", StringComparison.OrdinalIgnoreCase) || kv.Key.Contains("slots", StringComparison.OrdinalIgnoreCase)) {
                Console.WriteLine($"    Field: {cls.Name}/{col.Name}.{kv.Key} = {kv.Value}");
            }
        }
    }
}
Console.WriteLine($"\nDodi pvehicle count: {vdb.FindClass("pvehicle").GetCollections().Count()}");
Console.WriteLine($"Dodi frontend count: {vdb.FindClass("frontend").GetCollections().Count()}");
