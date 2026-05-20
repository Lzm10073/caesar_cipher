# Caesar Cipher 凯撒密码实验项目

## 项目简介
本项目是《信息安全概论》课程实验，使用 Python 实现了凯撒密码的加密与解密功能。

## 文件说明
| 文件名         | 功能说明                         |
|----------------|----------------------------------|
| `caesar.py`    | 核心代码文件，包含加密和解密函数 |
| `README.md`    | 项目说明文档（即本文件）         |

## 功能说明
1.  **加密函数 `caesar_encrypt(text, shift)`**
    对输入的文本进行凯撒加密，按指定的移位值 `shift` 对字母进行位移，非字母字符保持不变。
    - 示例：原文 `information security`，移位 `3`，加密结果为 `lqirupdwlrq vhfxulwb`

2.  **解密函数 `caesar_decrypt(ciphertext, shift)`**
    对凯撒加密后的文本进行解密，通过反向移位还原原文。
    - 示例：密文 `lqirupdwlrq vhfxulwb`，移位 `3`，解密结果为 `information security`

## 运行方式
在终端进入项目目录，执行以下命令：
```bash
python caesar.py