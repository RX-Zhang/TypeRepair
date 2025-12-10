import subprocess

# 定义参数列表
parameters = [
("dataset", "sample", "model"),
    ...
]

# 遍历参数列表并运行脚本
for param in parameters:
    command = [
        "python",
        "main.py",
        "--dataset", param[0],
        "--sample", param[1],
        "--model",param[2],
    ]

    # 打印命令以供调试
    print("Running command:", " ".join(command))

    # 执行命令
    result = subprocess.run(command, capture_output=True, text=True)

    # 打印标准输出和标准错误输出
    print("Output:\n", result.stdout)
    # print("\n")
    # print("Error:\n", result.stderr)
