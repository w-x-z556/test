#!/bin/bash

if [ $# -ne 3 ]; then
    echo "用法: $0 <目标文件> <搜索内容> <结果保存文件>"
    echo "示例: $0 test.txt \"error\" result.log"
    exit 1
fi

target_file="$1"
search_content="$2"
result_file="$3"

# 检查目标文件是否存在
if [ ! -f "$target_file" ]; then
    echo "错误: 文件 '$target_file' 不存在!"
    exit 1
fi

grep -n "$search_content" "$target_file" | tee "$result_file"

# 检查命令执行结果
if [ $? -eq 0 ]; then
    echo "搜索完成，结果已保存到: $result_file"
else
    echo "未在文件中找到内容: '$search_content'"