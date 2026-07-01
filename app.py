def run_report(cmd_arg):
    import subprocess
    subprocess.Popen("echo " + cmd_arg, shell=True)
