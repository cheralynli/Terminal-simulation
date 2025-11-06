def ls(sys_state, args=None):
    return sorted(sys_state)

def mkdir(sys_state, args): #makes new directory if directory doesn't already exist
    directory_name= args[0]
    if directory_name in sys_state:
        assert f"Directory {directory_name} already exists."
    else:
        sys_state.append(directory_name)
    return f"Directory '{directory_name}' created."

def touch(sys_state, args): #makes new file if file doesn't already exist
    file_name= args[0]
    if file_name in sys_state:
        assert f"File {file_name} already exists."
    else:
        sys_state.append(file_name)
    return f"File {file_name} created."

def unix_filter(sys_state, args): #filters items based on pattern
    pattern= args[0]
    if pattern =="/":
        output= [item for item in sys_state if item.startswith("/")]
        return sorted(output)
    else:
        output= [item for item in sys_state if item.endswith(pattern)]
        return sorted(output)

def process_command(sys_state,command):
    split_command= command.split()
    op,args= split_command[0].strip().upper(), split_command[1:]
    if op== 'LS':
        return ls(sys_state)
    elif op== 'MKDIR':
        return mkdir(sys_state, args)
    elif op== 'TOUCH':
        return touch(sys_state, args)
    elif op== 'FILTER':
        return unix_filter(sys_state, args)
    else:
        assert "Unknown command!!"
    return output

def is_valid_command(cmd):
    if not cmd.strip():
        return False
    parts = cmd.strip().split()
    op = parts[0].upper()
    args = parts[1:]
    if op == 'LS':
        return len(args) == 0
    elif op == 'MKDIR':
        if len(args) != 1:
            return False
        dir_name = args[0]
        return dir_name.startswith('/') and '.' not in dir_name
    elif op == 'TOUCH':
        if len(args) != 1:
            return False
        file_name = args[0]
        return not file_name.startswith('/')
    elif op == 'FILTER':
        if len(args) != 1:
            return False
        pattern = args[0]
        return pattern.startswith('.') or pattern == '/'
    return False

def user_interface(sys_state):
    try:
        while True:
            try:
                full_command = input("$ ").strip()
                if not full_command:
                    continue
                sub_commands = [cmd.strip() for cmd in full_command.split("&&") if cmd.strip()]
                valid_commands = list(filter(lambda cmd: is_valid_command(cmd), sub_commands))
                output = list(map(lambda cmd: process_command(sys_state, cmd), valid_commands))
                print(output) 
            except EOFError:
                break
            except KeyboardInterrupt:
                break
    except Exception:
        pass

if __name__ == "__main__":
    init_state = ['/Desktop', '/Documents', '/home','test.txt']
    user_interface(init_state)