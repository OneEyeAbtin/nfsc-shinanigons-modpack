using System;
using System.Linq;
using System.Reflection;

class InspectProg {
    static void Main() {
        var endAsm = typeof(Endscript.Core.Launch).Assembly;
        foreach (var name in new[] { "OptionState", "EndError", "Version" }) {
            foreach (var t in endAsm.GetTypes().Where(t => t.Name.Contains(name))) {
                Console.WriteLine($"TYPE {t.FullName}");
                foreach (var p in t.GetProperties())
                    Console.WriteLine($"  prop {p.PropertyType.Name} {p.Name}");
                foreach (var f in t.GetFields())
                    Console.WriteLine($"  field {f.FieldType.Name} {f.Name}");
            }
        }
        // Check Launch.Usage / LoadLinks / CheckEndscript / CheckFiles
        var lt = typeof(Endscript.Core.Launch);
        Console.WriteLine("=== Launch methods ===");
        foreach (var m in lt.GetMethods(BindingFlags.Public | BindingFlags.Static | BindingFlags.Instance | BindingFlags.DeclaredOnly).Where(m => !m.IsSpecialName))
            Console.WriteLine($"  {m.ReturnType.Name} {m.Name}({string.Join(", ", m.GetParameters().Select(p => p.ParameterType.Name + " " + p.Name))})");
    }
}
