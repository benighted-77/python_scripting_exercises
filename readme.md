# Python Security & Automation Exercises

my own rendition of some cybersecurity exercises to practice my python scripting (no ai was harmed in the process so the results are not perfect)

## 📁 Repository Catalog

| Script Name | Practical Purpose | Core Logic & Implementation |
| :--- | :--- | :--- |
| `basic.py` | **Static Firewall Log Parser**<br>Scans an array of raw firewall log strings to extract and compile a list of blocked IP addresses. | Uses a loop to process string elements, tokenizing each line via `.split()` and evaluating membership (`"BLOCKED" in new_list`) to isolate indices. |
| `port_scan.py` | **Port-to-Service Mapper**<br>Cross-references an array of open ports discovered on a target machine against a dictionary of well-known networking services. | Uses conditional dictionary lookups (`if port in common_ports`) to match standard services or tag unknown configurations. |
| `password_strength_checker.py` | **Interactive Complexity Evaluator**<br>Enforces a strict local security policy on user passwords, running continuously until a safe input is given. | Implements a looping control structure (`while True`) backed by sequential regex lookups (`re.search`) for casing, digits, and special symbols (`[\W_]`). |
| `log_parser.py` | **Auth Log Analytics & Brute-Force Tracker**<br>Parses authentication logs to flag threat actors attempting brute-force attacks or unauthorized privilege escalation. | Leverages localized case-folding (`.casefold()`) to match `WARN` and `ERROR` tags exactly, using an index tracking mechanism to count individual IP occurrences. |
| `file_hasher.py` | **File Integrity & Duplicate Finder**<br>Recursively audits files within target directories to identify data duplicates via cryptographic checking. | Employs `pathlib.rglob()` to discover text assets, reads them as binary strings (`rb`), generates `SHA-256` signatures, and maps hashes to lists of path strings. |
| `ceaser.py` | **Interactive Caesar Cipher Tool**<br>A script featuring operational routing to encrypt or decrypt alphabetical strings using custom shifts. | Utilizes mathematical normalization via ASCII offsets (`ord(i) - 65` / `ord(i) - 97`), shifting logic, and modular rotation (`% 26`) while preserving formatting. |

---

## 🛠️ Usage Instructions

### Environment Verification
Confirm you are running a modern Python 3 interpreter environment:
```bash
python3 --version
