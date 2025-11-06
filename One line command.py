def ls(sys_state, args=None):
    return sorted(sys_state)

def mkdir(sys_state, args): #makes new directory if directory doesn't already exist
    directory_name= args[0]
    if directory_name in sys_state:
        assert f"Directory {directory_name} already exists."
    else:
        sys_state.append(directory_name)
    return f"Directory '{directory_name}' created"

def touch(sys_state, args): #makes new file if file doesn't already exist
    file_name= args[0]
    if file_name in sys_state:
        assert f"File {file_name} already exists."
    else:
        sys_state.append(file_name)
    return f"File {file_name} created"

def unix_filter(sys_state, args): #filters items based on pattern
    pattern= args[0]
    if pattern =="/":
        output= [item for item in sys_state if item.startswith("/")]
        return output
    else:
        output= [item for item in sys_state if item.endswith(pattern)]
        return output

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

def user_interface(sys_state):
    try:
        while True:
            try:
                full_command = input("$ ").strip()
                output = process_command(sys_state, full_command)
                if isinstance(output, list):
                    print(output)
                else:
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