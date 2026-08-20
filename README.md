# Wordlist Injector

A fast, memory-efficient command-line utility for modifying password dictionaries and wordlists. `wordlist-injector` allows you to automatically interleave specific passwords, default credentials, or target strings at set line intervals throughout a file.

Designed for penetration testing, security auditing, and password spraying preparation, it streams files line-by-line to process massive wordlists (such as `rockyou.txt`) without consuming excessive RAM.

---

## Features

* **Low Memory Footprint:** Streams data line-by-line; effortlessly handles multi-gigabyte dictionary files.
* **Custom Intervals:** Inject any string after every $N$ lines.
* **Global CLI Tool:** Installs as a system command for seamless terminal workflows on Kali Linux, macOS, and Linux.

---

## Installation

### Prerequisites

* Python 3.6+
* `pip` and `git`

### Build from Source

```bash
# Clone the repository
git clone [https://github.com/YOUR_USERNAME/wordlist-injector.git](https://github.com/YOUR_USERNAME/wordlist-injector.git)

# Navigate to the project directory
cd wordlist-injector

# Install as a global system command
sudo pip install .