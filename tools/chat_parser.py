#!/usr/bin/env python3
"""
微信/QQ聊天记录解析器
支持从 WeChatMsg、PyWxDump 等工具导出的聊天记录
"""

import argparse
import json
import os
import sqlite3
import sys
from datetime import datetime


def parse_wechat_json(filepath, target_name):
    """解析微信/QQ JSON 导出格式"""
    messages = []

    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # 尝试不同的 JSON 结构
        if isinstance(data, list):
            # 直接是消息列表
            for msg in data:
                if isinstance(msg, dict):
                    sender = msg.get('sender', '')
                    content = msg.get('content', '')
                    timestamp = msg.get('timestamp', '')

                    # 只保留与目标相关的消息
                    if target_name in sender or sender == target_name:
                        messages.append({
                            'sender': sender,
                            'content': content,
                            'timestamp': timestamp
                        })
        elif isinstance(data, dict):
            # 检查是否是 QQ 聊天记录导出格式 (qq-chat-exporter)
            if 'messages' in data:
                # QQ 聊天记录导出格式
                for msg in data.get('messages', []):
                    if isinstance(msg, dict):
                        sender_info = msg.get('sender', {})
                        sender_name = sender_info.get('name', '')
                        content_elem = msg.get('content', {})
                        content = content_elem.get('text', '')
                        timestamp = msg.get('timestamp', '')

                        # 只保留与目标相关的消息
                        if target_name in sender_name or sender_name == target_name:
                            messages.append({
                                'sender': sender_name,
                                'content': content,
                                'timestamp': timestamp
                            })
            else:
                # 通用嵌套结构
                chats = data.get('chats', []) or data.get('messages', [])
                for chat in chats:
                    sender = chat.get('sender', chat.get('from', ''))
                    content = chat.get('content', chat.get('text', ''))
                    timestamp = chat.get('timestamp', chat.get('time', ''))

                    if target_name in sender or sender == target_name:
                        messages.append({
                            'sender': sender,
                            'content': content,
                            'timestamp': timestamp
                        })
    except Exception as e:
        print(f"解析 JSON 失败: {e}", file=sys.stderr)

    return messages


def parse_wechat_sqlite(db_path, target_name):
    """解析微信 SQLite 数据库"""
    messages = []

    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # 尝试不同的表结构
        tables = ['messages', 'msg', 'Message']
        table_name = None

        for table in tables:
            try:
                cursor.execute(f"SELECT name FROM sqlite_master WHERE type='table' AND name='{table}'")
                if cursor.fetchone():
                    table_name = table
                    break
            except:
                continue

        if not table_name:
            print("未找到消息表", file=sys.stderr)
            return messages

        # 查询与目标相关的消息
        query = f"""
            SELECT talker, content, createTime, type
            FROM {table_name}
            WHERE talker LIKE ? OR content LIKE ?
            LIMIT 1000
        """

        cursor.execute(query, (f'%{target_name}%', f'%{target_name}%'))

        for row in cursor.fetchall():
            messages.append({
                'sender': row[0],
                'content': row[1],
                'timestamp': row[2],
                'type': row[3]
            })

        conn.close()
    except Exception as e:
        print(f"解析 SQLite 失败: {e}", file=sys.stderr)

    return messages


def format_messages(messages, target_name, output_file):
    """格式化消息输出"""
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(f"# {target_name} 的聊天记录\n\n")
        f.write(f"共 {len(messages)} 条消息\n\n")
        f.write("---\n\n")

        for msg in messages:
            sender = msg.get('sender', 'unknown')
            content = msg.get('content', '')
            timestamp = msg.get('timestamp', '')

            # 简单的时间格式化
            if timestamp:
                try:
                    dt = datetime.fromtimestamp(int(timestamp))
                    time_str = dt.strftime('%Y-%m-%d %H:%M:%S')
                except:
                    time_str = str(timestamp)
            else:
                time_str = '未知时间'

            f.write(f"## {sender} [{time_str}]\n\n")
            f.write(f"{content}\n\n")
            f.write("---\n\n")


def main():
    parser = argparse.ArgumentParser(description='解析微信/QQ聊天记录')
    parser.add_argument('--file', '-f', required=True, help='聊天记录文件路径')
    parser.add_argument('--target', '-t', required=True, help='目标人物名称')
    parser.add_argument('--output', '-o', default='/tmp/chat_out.txt', help='输出文件路径')

    args = parser.parse_args()

    # 检测文件类型
    filepath = args.file

    # 尝试 JSON 格式
    if filepath.endswith('.json'):
        print(f"检测到 JSON 格式，解析 {filepath}...")
        messages = parse_wechat_json(filepath, args.target)
    # 尝试 SQLite 格式
    elif filepath.endswith('.db') or filepath.endswith('.sqlite'):
        print(f"检测到 SQLite 格式，解析 {filepath}...")
        messages = parse_wechat_sqlite(filepath, args.target)
    else:
        # 默认尝试 JSON
        print(f"尝试解析为 JSON 格式...")
        messages = parse_wechat_json(filepath, args.target)

    # 输出格式化结果
    format_messages(messages, args.target, args.output)
    print(f"解析完成，共 {len(messages)} 条消息")
    print(f"输出文件: {args.output}")


if __name__ == '__main__':
    main()
