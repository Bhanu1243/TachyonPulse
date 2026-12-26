
import ast
import sys
from pathlib import Path


BLOCKING_CALLS = {
    "time.sleep": "Blocking sleep",
    "requests.get": "Synchronous HTTP request",
    "requests.post": "Synchronous HTTP request",
    "subprocess.run": "Synchronous subprocess execution",
    "os.system": "Synchronous system command",
}


class AsyncBlockingVisitor(ast.NodeVisitor):
    def __init__(self, filename):
        self.filename = filename
        self.async_depth = 0
        self.findings = []

    def visit_AsyncFunctionDef(self, node):
        self.async_depth += 1
        self.generic_visit(node)
        self.async_depth -= 1

    def visit_FunctionDef(self, node):
        # A normal nested function is not itself an async function.
        return

    def visit_Lambda(self, node):
        return

    def visit_Call(self, node):
        if self.async_depth > 0:
            name = self.get_call_name(node.func)

            if name in BLOCKING_CALLS:
                self.findings.append({
                    "file": self.filename,
                    "line": node.lineno,
                    "function": name,
                    "issue": BLOCKING_CALLS[name],
                    "severity": "HIGH"
                })

        self.generic_visit(node)

    @staticmethod
    def get_call_name(node):
        parts = []

        while isinstance(node, ast.Attribute):
            parts.append(node.attr)
            node = node.value

        if isinstance(node, ast.Name):
            parts.append(node.id)

        return ".".join(reversed(parts))


def analyze_file(file_path):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    source = path.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(path))

    visitor = AsyncBlockingVisitor(path.name)
    visitor.visit(tree)

    return visitor.findings


def main():
    if len(sys.argv) != 2:
        print("Usage: python async_block_detector.py <python_file>")
        return

    try:
        findings = analyze_file(sys.argv[1])

        print("\nTachyonPulse - Async Blocking Call Detector")
        print("=" * 55)

        if not findings:
            print("No known blocking calls found inside async functions.")
        else:
            print(f"Found {len(findings)} potential blocking call(s):\n")

            for item in findings:
                print(f"File     : {item['file']}")
                print(f"Line     : {item['line']}")
                print(f"Function : {item['function']}")
                print(f"Issue    : {item['issue']}")
                print(f"Severity : {item['severity']}")
                print("-" * 40)

        print("\nAnalysis completed.")

    except (OSError, SyntaxError) as error:
        print(f"Analysis error: {error}")


if __name__ == "__main__":
    main()
