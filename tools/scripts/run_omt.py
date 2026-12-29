import os, sys, binascii, shutil

def run_omt(omt_path, game_dir):
    omt_path = os.path.abspath(omt_path)
    omt_dir = os.path.dirname(omt_path)
    game_dir = os.path.abspath(game_dir)
    print(f'[run_omt] Script:  {omt_path}')
    print(f'[run_omt] GameDir: {game_dir}')

    with open(omt_path, 'r', encoding='utf-8-sig', errors='replace') as f:
        lines = f.readlines()

    # Batch stream replacements per file so we only read/write large STREAML5RA.BUN once!
    stream_ops = {}
    models_added = 0
    files_copied = 0

    for lineno, raw in enumerate(lines, 1):
        s = raw.strip()
        if not s or s.startswith('//') or s.startswith('#'):
            continue
        if s.startswith('add_model_to_file '):
            parts = s.split()
            if len(parts) < 3:
                raise ValueError(f'Bad add_model_to_file at L{lineno}: {s}')
            src = os.path.normpath(os.path.join(omt_dir, parts[1]))
            dst = os.path.normpath(os.path.join(game_dir, parts[2]))
            data = open(src, 'rb').read()
            with open(dst, 'ab') as f_out:
                f_out.write(data)
            models_added += 1
            print(f'  [ADD_MODEL] +{len(data)} B ({parts[1]} -> {parts[2]})')
        elif s.startswith('find_hash_and_replace '):
            parts = s.split()
            if len(parts) < 4:
                raise ValueError(f'Bad find_hash_and_replace at L{lineno}: {s}')
            target = os.path.normpath(os.path.join(game_dir, parts[1]))
            old_b = binascii.unhexlify(parts[2])
            new_b = binascii.unhexlify(parts[3])
            if len(old_b) != len(new_b):
                raise ValueError(f'Hash length mismatch at L{lineno}: {parts[2]} vs {parts[3]}')
            stream_ops.setdefault(target, []).append((parts[2], parts[3], old_b, new_b))
        elif s.startswith('copy_file '):
            parts = s.split()
            if len(parts) < 3:
                raise ValueError(f'Bad copy_file at L{lineno}: {s}')
            src = os.path.normpath(os.path.join(omt_dir, parts[1]))
            dst = os.path.normpath(os.path.join(game_dir, parts[2]))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copyfile(src, dst)
            files_copied += 1
            print(f'  [COPY_FILE] {parts[1]} -> {parts[2]}')
        else:
            print(f'  [WARN L{lineno}] Unrecognized OMT line: {s}')

    total_replacements = 0
    for target, ops in stream_ops.items():
        data = open(target, 'rb').read()
        file_hits = 0
        for old_hex, new_hex, old_b, new_b in ops:
            cnt = data.count(old_b)
            if cnt > 0:
                data = data.replace(old_b, new_b)
                file_hits += cnt
        with open(target, 'r+b') as f_out:
            f_out.seek(0)
            f_out.write(data)
        total_replacements += file_hits
        print(f'  [HASH_REPLACE] {os.path.relpath(target, game_dir)}: {len(ops)} rules, {file_hits} occurrences replaced')

    print(f'[run_omt] DONE! models_added={models_added}, hash_hits={total_replacements}, files_copied={files_copied}')

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print('Usage: run_omt.py <script.omt> <gameDir>')
        sys.exit(2)
    run_omt(sys.argv[1], sys.argv[2])
