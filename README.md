# Cyrillic-Unicode-decoder-extension
# Burp Suite Pretty JSON Decoder 🧹✨

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![Burp Suite](https://img.shields.io/badge/Burp%20Suite-Compatible-green.svg)](https://portswigger.net/burp)

**Beautiful JSON viewer for Burp Suite!**  
**Fixes Cyrillic/Unicode issues** – No more `\uXXXX` garbage! 🇷🇺🇺🇿✅

## 🚀 **Features**
- ✅ **Auto-detects** JSON in HTTP **Responses**
- ✅ **Pretty-print** with **indent=2** (easy to read)
- ✅ **Full Unicode support** (`ensure_ascii=False`)
- ✅ **Read-only tab** – Safe & fast
- ✅ **Works on** `{` or `[` starting bodies

## 📥 **Installation** (30 seconds)
1. Save code as **`cyrillic_decoder_extension.py`**
2. **Burp** → **Extender** → **Extensions** → **Add**
3. **Extension type:** `Python` → Select file → **Next!** ✅

## 🎮 **Usage**
1. **Intercept/Open** a **Response** with JSON
2. New tab: **"Pretty JSON"** → **Magic!** 🎩

**Before:** `{"name":"\u043d\u0430\u043c\u0435"}`  
**After:** `{"name": "наме"}` 😍

## 💻 **Code Preview**
```python
# Key magic:
data = json.loads(body)
pretty = json.dumps(data, ensure_ascii=False, indent=2)
