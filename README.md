ReadMe
First install pycrptodome
pip install pycryptodome

Run the program

When the message asks for your secret input any message to encrypt it


Importing tools: 
Hashlib – built-in tool for creating SHA-256
from Crypto.Cipher import AES – Uses a modern AES to secure messages
from Crypto.Util.Padding import pad, unpad – Help to pad and unpad messages so they are the right length for AES
import os – This allows the program to talk to your operating system to get real random numbers
import base64 – Converts encrypted data into normal text so we can view it



CIA TRIAD
Confidentiality:
The AES encrypts the messages so that only people with the same key can decrypt and view the message.
Integrity:
SHA-256 keeps the integrity of the message before and after decryption. If one character is changed the hash won’t match and we can detect tampering. 
Availability:
Since this is a simple program, it can run on any computer when it needs to.
Entropy and Key Generation:
We need entropy so we can have unpredictable keys so attackers can’t guess our keys.
