import itertools
import os
import shutil

def loopgen(*args):        
    loops = []    
    for arg in args:
        subloops = []
        if not all(len(value) == len(next(iter(arg.values()))) for value in arg.values()):
            raise ValueError("All lists in the same loop level must have the same length.")
        for i in range(len(next(iter(arg.values())))):
            diclist = []
            for key in arg.keys():                
                diclist.append({key: arg[key][i]})
            subloops.append(diclist)
        loops.append(subloops)            
    combined_loops = list(itertools.product(*loops))
    return combined_loops

def replstr(input, output, replacements):
    with open(input, 'r') as file:
        filedata = file.read()    
    for old, new in replacements.items():
        print(replacements.items())
        nstr = filedata.count(old)
        if nstr > 0:
            print(f"Replaced {nstr} occurrence(s) of '{old}'")
        else:
            raise ValueError(f"'{old}' not found in the file.")        
        filedata = filedata.replace(old, new)   
    with open(output, 'w') as file:
        file.write(filedata)
    print(f"Updated file saved as {output}")

def matgen(basedeck, combined_loops, name_loops):
    for i, loop in enumerate(combined_loops):
        replists = [repls for replis in loop for repls in replis]
        replacements = {}
        for repl in replists:
            replacements.update(repl)
        input_name = basedeck
        output_name = f'ceer_{i+1}._cd'
        replstr(input_name, output_name, replacements)
    case_names = []
    for i, loop in enumerate(name_loops):
        lists = [ls for lis in loop for ls in lis]
        names = {}
        for l in lists:
            names.update(l)
        name_suffix = ''
        for key, value in names.items():
            name_suffix = name_suffix + f"{key}_{value}"        
        input_name = f'ceer_{i+1}._cd'
        output_name = f'autoceer_{name_suffix}._cd'
        shutil.move(input_name, output_name)
        case_names.append(output_name)
    print(case_names)
    return case_names

def casrun(case_names, store_dir, ifremove=True):
    for case in case_names:
        shutil.copy(case, 'autoceer._cd')
        os.system('cents_11200_xp.exe')
        if not os.path.exists(store_dir):
            os.makedirs(store_dir)
        if not os.path.exists(store_dir+'\\results'):
            os.makedirs(store_dir+'\\results')
        if not os.path.exists(store_dir+'\\ceers'):
            os.makedirs(store_dir+'\\ceers')
        store_file = case.replace('._cd', '.plt')
        store_file = store_file.replace('autoceer','results')
        store_path = os.path.join(store_dir,'results', store_file)
        shutil.move('results.plt', store_path)
        case_path = os.path.join(store_dir, 'ceers', case)
        shutil.move(case, case_path)
    if ifremove:
        for file in os.listdir():
            if file.endswith('._lg'):
                os.remove(file)
    

if __name__ == "__main__":
    caseloop1 = {
        r'do (InitialConditionsModel\ic_100_be._cd)':[f'do (InitialConditionsModel\\ic_{i}_be._cd)' for i in [90, 80]],
        'CTL_TURB_DEMAND = 1':[f'CTL_TURB_DEMAND = {i}' for i in [0.8868, 0.7766]]
    }
    caseloop2 = {
        r'do (InitialConditionsModel\1pcm._cd)': [f'do (InitialConditionsModel\\{i}pcm._cd)' for i in [1,3]]
    }    
    nameloop1 = {
        'power': [f"{i}" for i in [90, 80]],
        'demand': [f"{i}" for i in [0.8868, 0.7766]]
    }
    nameloop2 = {
        'pcm': [f"{i}" for i in [1,3]]
    }

    caseloop = loopgen(caseloop1, caseloop2)
    nameloop = loopgen(nameloop1, nameloop2)

    cases = matgen('basedeck._cd', caseloop, nameloop)
    casrun(cases, '.\\store', ifremove=True)
