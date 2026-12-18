import unreal as u, os, re
from pathlib import Path
e=Path(u.Paths.convert_relative_path_to_full(u.Paths.engine_dir()))/"Binaries/Win64"
for dll,keys in [('CoreUObject',['?StaticFindObject@@']),('Core',['??0FName@@']),('UnrealEd',['?CompileStructure@','?AddVariable@FStructure','?RenameVariable@FStructure','?ChangeVariableType@FStructure']),('BlueprintEditorLibrary',['?GetBasicTypeByName@'])]:
    names=re.findall(rb'[?][!-~]{5,}?\x00',(e/('UnrealEditor-'+dll+'.dll')).read_bytes())
    print('LK '+dll+' '+str([s[:-1].decode() for s in names if any(s.startswith(k.encode()) for k in keys)][:35]))
print('LK '+str([x for x in dir(u) if 'truct' in x and 'actory' in x]))
w=u.load_asset('/Game/UI/WBP_Main')
g=u.BlueprintGraphEditor.get_graph_editor_by_name(w,'EventGraph')
for n in g.list_all_nodes():
 print('LK '+n.get_name()+' '+n.get_node_title()+' '+str([(str(p.get_pin_name()),p.get_pin_value()) for p in n.list_input_pins()]))

