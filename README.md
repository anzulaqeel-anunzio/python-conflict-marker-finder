# Git Conflict Marker Finder

A failsafe tool to scan your project for accidentally committed git merge conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`). It ensures your production code doesn't crash due to unmerged changes.

<!-- Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742 -->

## Features

*   **Fast Scanning**: Checks file headers for conflict patterns.
*   **Universal**: Works on all text-based files.
*   **Zero Dependencies**: Pure Python.

## Usage

```bash
python run_finder.py [path]
```

### Examples

**1. Scan Project**
```bash
python run_finder.py src/
```

**2. Detects**
```text
<<<<<<< HEAD
var x = 1;
=======
var x = 2;
>>>>>>> feature/branch
```

## Requirements

*   Python 3.x

## Contributing

Developed for Anunzio International by Anzul Aqeel.
Contact: +971545822608 or +971585515742

## License

MIT License. See [LICENSE](LICENSE) for details.


---
### 🔗 Part of the "Ultimate Utility Toolkit"
This tool is part of the **[Anunzio International Utility Toolkit](https://github.com/anzulaqeel-anunzio/ultimate-utility-toolkit)**.
Check out the full collection of **180+ developer tools, scripts, and templates** in the master repository.

Developed for Anunzio International by Anzul Aqeel.
