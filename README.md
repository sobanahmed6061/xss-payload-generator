# XSS Payload Generator
**Author:** Soban Ahmed | **Organization:** ITSOLERA (PVT) LTD  
**Purpose:** Educational payload generation for authorized testing only

---

## ⚠️ Ethical Disclaimer
This tool is for **educational and authorized testing ONLY**.  
Use only on systems you have written permission to test.  
Aligned with OWASP Code of Ethics.

---

## Installation
```bash
git clone https://github.com/sobanahmed6061/xss-payload-generator.git
cd xss-payload-generator
pip install -r requirements.txt
```

## Usage
```bash
# All payloads to terminal
python3 main.py --module xss

# Specific type
python3 main.py --module xss --type reflected

# Specific context
python3 main.py --module xss --type reflected --context html

# With encoding
python3 main.py --module xss --encode url

# With WAF bypass techniques
python3 main.py --module xss --bypass

# Export all formats at once
python3 main.py --module xss --bypass --output all

# Show defensive notes
python3 main.py --module xss --defensive --no-banner

# Show stats
python3 main.py --module xss --stats --no-banner
```

---

## Output Formats
| Flag | Output | Description |
|------|--------|-------------|
| `--output cli` | Terminal | Print to screen |
| `--output json` | .json file | Machine-readable export |
| `--output txt` | .txt file | Plain text catalog |
| `--output burp` | .txt file | Burp Suite Intruder list |
| `--output zap` | .txt file | OWASP ZAP Fuzzer list |
| `--output all` | All files | Export every format |

---

## Payload Coverage
| Type | Count |
|------|-------|
| Reflected XSS | 147 |
| Stored XSS | 60 |
| DOM-based XSS | 26 |
| **Total** | **233** |

---

## Modules
- ✅ XSS — 233 payloads (reflected, stored, DOM)

---

## Testing Results
Tested on DVWA (localhost) with security level: Low  
- ✅ Manual XSS confirmed via browser
- ✅ Burp Suite Intruder — 247 payloads tested
- ✅ OWASP ZAP Fuzzer — Reflected XSS alerts detected

---

## References
- [OWASP XSS](https://owasp.org/www-community/attacks/xss/)
- [PortSwigger XSS Cheat Sheet](https://portswigger.net/web-security/cross-site-scripting/cheat-sheet)
- [OWASP Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
```

Save: `Ctrl+O → Enter → Ctrl+X`

---

After that, your project is **complete!** 🎯
```
✅ XSS module (233 payloads)
✅ Burp Suite export + tested
✅ ZAP export + tested  
✅ DVWA manual testing
✅ README.md
