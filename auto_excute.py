import subprocess

def run_c_program(program_path, input_file=None):
    command = [program_path]+input_file
    print(command)

    try:
        #print("ssd:"+program_path+" trace: "+input_file[1])
        process = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,bufsize=1, universal_newlines=True)
        while True:
             process.stdin.flush()
             output = process.stdout.readline()
             if output == '' and process.poll() is not None:
                break
             print(output,end="",flush=True)
        if result.returncode == 0:
            print("程序成功执行")
        else:
            print(f"程序执行失败，返回码: {result.returncode}")
            print("trace: "+ input_file[2])
            print("错误输出:\n", result.stderr)
    except Exception as e:
        print(f"发生错误: {e}")
        print("trace: "+ input_file[2])

if __name__ == "__main__":
    c_program_path = "./ssd"  # 替换为你的C语言程序的路径
    arg = [
        # ["1","/home/pigeon/code/trace/1616_0.csv","4"],   #128mb/4(final num)
        # ["1","/home/pigeon/code/trace/ts_0.csv","4"],
        # ["1","/home/pigeon/code/trace/hm_0.csv","4"],
        # ["1","/home/pigeon/code/trace/1614_0.csv","4"],
        ["1","/home/pigeon/code/trace/1617_0.csv","4"],
        ["1","/home/pigeon/code/trace/1619_0.csv","4"],
        # ["1","/home/pigeon/code/trace/1620_0.csv","4"],
        # ["1","/home/pigeon/code/trace/1618_3.csv","4"],
        # ["1","/home/pigeon/code/trace/49.csv","4"],
        # ["1","/home/pigeon/code/trace/50.csv","4"],
        ["1","/home/pigeon/code/trace/57.csv","4"],

        # ["1","/home/pigeon/code/trace/1618_0.csv","4"],
        # ["1","/home/pigeon/code/trace/src2_0.csv","4"],
        # ["1","/home/pigeon/code/trace/mds_0.csv","4"],
        ["1","/home/pigeon/code/trace/wdev_0.csv","4"],
        # ["1","/home/pigeon/code/trace/web_0.csv","4"],
        # ["1","/home/pigeon/code/trace/src2_2.csv","4"],
        # ["1","/home/pigeon/code/trace/stg_0.csv","4"],
        # ["1","/home/pigeon/code/trace/usr_0.csv","4"],
        ["1","/home/pigeon/code/trace/108.csv","4"],
        # ["1","/home/pigeon/code/trace/127.csv","4"],
        ["1","/home/pigeon/code/trace/139.csv","4"],
        # ["1","/home/pigeon/code/trace/149.csv","4"],
        # ["1","/home/pigeon/code/trace/188.csv","4"],
    ]
    result = subprocess.run(["make","clean"], shell=False, text=True, capture_output=True)
    print("程序输出:\n", result.stdout)
    result = subprocess.run(["make","all"], shell=False, text=True, capture_output=True)
    print("程序输出:\n", result.stdout)
    for i in arg:
        run_c_program(c_program_path,i)
