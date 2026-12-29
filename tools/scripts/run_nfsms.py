import os, sys, shutil, subprocess, shlex

OGVI_RUNNER = r'<SCRATCH_DIR>\OgviAutoRunner\bin\Release\net9.0-windows\OgviAutoRunner.exe'
NATIVE_CMDS = {
    'append_array', 'version', 'game', 'resize_field', 'update_field',
    'copy_node', 'add_node', 'change_vault', 'copy_fields', 'delete_node',
    'add_field', 'delete_field', 'rename_node', 'move_node', 'add_overwrite',
    'copy_overwrite', 'resize_collection', 'update_collection'
}
SKIP_CMDS = {'ui_text', 'ui_image', 'ui_control', 'author', 'title', 'description', 'version', 'game'}

def flatten_file(path, selected_opts, game_dir, out_lines, file_ops, visited_depth=0):
    if visited_depth > 20:
        raise RuntimeError(f'Too deep recursion at {path}')
    base_dir = os.path.dirname(os.path.abspath(path))
    with open(path, 'r', encoding='utf-8-sig', errors='replace') as f:
        lines = f.readlines()

    active_stack = []
    for lineno, raw in enumerate(lines, 1):
        s = raw.strip()
        if not s or s.startswith('#') or s.startswith('//'):
            continue
        parts = s.split(None, 2)
        cmd = parts[0].lower()

        if cmd == 'ui_option':
            if len(parts) < 3:
                continue
            grp, val = parts[1], parts[2].strip()
            if active_stack and active_stack[-1][0] == grp and active_stack[-1][1] == val:
                active_stack.pop()
            else:
                keep = (selected_opts.get(grp) == val)
                active_stack.append((grp, val, keep))
            continue

        if any(not keep for _, _, keep in active_stack):
            continue

        if cmd in SKIP_CMDS or cmd.startswith('ui_text'):
            continue
        elif cmd == 'script':
            rel = s[len('script'):].strip().strip('"')
            sub = os.path.normpath(os.path.join(base_dir, rel))
            if not os.path.exists(sub):
                raise FileNotFoundError(f'Included script not found: {sub} (from {path}:{lineno})')
            flatten_file(sub, selected_opts, game_dir, out_lines, file_ops, visited_depth + 1)
        elif cmd == 'folder_create':
            rel = s[len('folder_create'):].strip().strip('"')
            file_ops.append(('mkdir', os.path.join(game_dir, rel), None))
        elif cmd == 'file_copy':
            toks = shlex.split(s, posix=False)
            if len(toks) >= 3:
                src = os.path.normpath(os.path.join(base_dir, toks[1].strip('"')))
                dst = os.path.normpath(os.path.join(game_dir, toks[2].strip('"')))
                file_ops.append(('copy', src, dst))
            else:
                raise ValueError(f'Bad file_copy at {path}:{lineno}: {s}')
        elif cmd in NATIVE_CMDS:
            # Translate legacy VltEd 4.6 syntax to OGVI/VaultLib syntax
            norm_s = s
            if ' MODEL Visual ' in norm_s:
                norm_s = norm_s.replace(' MODEL Visual ', ' MODEL Value ')
            elif ' MODEL Collision ' in norm_s:
                continue
            for bm in ('BodyDive', 'BodyRoll', 'BodySquat'):
                if f' {bm} MaxG ' in norm_s:
                    norm_s = norm_s.replace(f' {bm} MaxG ', f' {bm} MaxGs ')
            if ' TurboSND[' in norm_s and '] Collection ' in norm_s:
                norm_s = norm_s.replace('] Collection ', '] ReferencedRow CollectionKey ')
            out_lines.append(norm_s)
        else:
            print(f'[WARN] Unrecognized directive at {path}:{lineno}: {s}')
            out_lines.append(s)

def main():
    if len(sys.argv) < 3:
        print('Usage: run_nfsms.py <script.nfsms> <gameDir> [--allow-errors] [group=val ...]')
        sys.exit(2)
    script_path = os.path.abspath(sys.argv[1])
    game_dir = os.path.abspath(sys.argv[2])
    allow_errors = False
    selected_opts = {}
    for arg in sys.argv[3:]:
        if arg == '--allow-errors':
            allow_errors = True
        elif '=' in arg:
            k, v = arg.split('=', 1)
            selected_opts[k] = v

    out_lines = []
    file_ops = []
    flatten_file(script_path, selected_opts, game_dir, out_lines, file_ops)

    for op, a, b in file_ops:
        if op == 'mkdir':
            os.makedirs(a, exist_ok=True)
            print(f'  [MKDIR] {a}')
        elif op == 'copy':
            os.makedirs(os.path.dirname(b), exist_ok=True)
            shutil.copy2(a, b)
            print(f'  [COPY] {a} -> {b}')

    flat_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '_flattened_temp.nfsms')
    with open(flat_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(out_lines) + '\n')

    print(f'[run_nfsms] Flattened {os.path.basename(script_path)} -> {len(out_lines)} commands, {len(file_ops)} file ops')
    global_dir = os.path.join(game_dir, 'GLOBAL')
    cmd = [OGVI_RUNNER, flat_path, global_dir]
    if allow_errors:
        cmd.append('--allow-errors')
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.stdout: print(r.stdout.strip())
    if r.stderr: print(r.stderr.strip())
    sys.exit(r.returncode)

if __name__ == '__main__':
    main()
