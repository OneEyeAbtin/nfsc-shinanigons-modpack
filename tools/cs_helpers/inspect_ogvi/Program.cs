using System;
using System.Linq;
using System.Reflection;

class P {
    static void Main() {
        var modAsm = Assembly.LoadFrom(@"<OGVI_DIR>\plugins\Attribulator.Plugins.ModScript\Attribulator.Plugins.ModScript.dll");
        foreach (var t in modAsm.GetTypes().Where(t => t.Name.Contains("Plugin") || t.Name.Contains("ModScriptService"))) {
            Console.WriteLine($"TYPE {t.FullName}");
            foreach (var m in t.GetMethods(BindingFlags.Public | BindingFlags.NonPublic | BindingFlags.Instance | BindingFlags.Static | BindingFlags.DeclaredOnly))
                Console.WriteLine($"  {m.ReturnType.Name} {m.Name}({string.Join(", ", m.GetParameters().Select(p => p.ParameterType.Name + " " + p.Name))})");
        }
        var vltAsm = Assembly.LoadFrom(@"<OGVI_DIR>\VaultLib.Core.dll");
        var dbT = vltAsm.GetType("VaultLib.Core.DB.Database");
        Console.WriteLine($"TYPE {dbT?.FullName}");
        foreach (var c in dbT.GetConstructors())
            Console.WriteLine($"  ctor({string.Join(", ", c.GetParameters().Select(p => p.ParameterType.Name + " " + p.Name))})");
        foreach (var m in dbT.GetMethods(BindingFlags.Public | BindingFlags.Instance | BindingFlags.DeclaredOnly).Where(m => !m.IsSpecialName))
            Console.WriteLine($"  {m.ReturnType.Name} {m.Name}({string.Join(", ", m.GetParameters().Select(p => p.ParameterType.Name + " " + p.Name))})");
        var apiAsm = Assembly.LoadFrom(@"<OGVI_DIR>\Attribulator.ModScript.API.dll");
        var cmdT = apiAsm.GetType("Attribulator.ModScript.API.IModScriptCommand");
        Console.WriteLine($"TYPE {cmdT?.FullName}");
        foreach (var m in cmdT.GetMethods())
            Console.WriteLine($"  {m.ReturnType.Name} {m.Name}({string.Join(", ", m.GetParameters().Select(p => p.ParameterType.Name + " " + p.Name))})");
    }
}
