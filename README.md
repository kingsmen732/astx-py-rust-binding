# astx-rs
## Overview

This project allows you to:
1. Define Python function signatures with type hints
2. Automatically generate corresponding Rust function stubs with PyO3 bindings
3. Implement the actual logic in Rust for performance-critical operations
4. Use the compiled functions directly from Python

## Features

- ✨ Automatic type conversion (Python → Rust)
- 🔄 AST-based code generation
- 🦀 PyO3 integration for seamless Python-Rust interop
- 🚀 Maturin for easy building and packaging

## Prerequisites

- **Python**: 3.8 or higher
- **Rust**: Latest stable version
- **uv**: Modern Python package manager (recommended) or pip

## Installation

### 1. Install Rust

```bash
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
source $HOME/.cargo/env
```

### 2. Install uv (Recommended)

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Or using pip:
```bash
pip install uv
```

### 3. Clone the Repository

```bash
git clone https://github.com/sanjay7178/astx-py-rust-binding.git
cd astx-py-rust-binding
```

### 4. Set Up the Environment

```bash
uv sync
```

This will create a virtual environment and install all dependencies.

## Usage

### Step 1: Define Python Function Signatures

Edit `bindings_src.py` with your function signatures:

```python
def add(a: int, b: int) -> int:
    return a + b

def greet(name: str) -> str:
    return "Hello " + name
```

### Step 2: Generate Rust Bindings

Run the binding generator:

```bash
python gen_bindings.py
```

This creates `src/lib.rs` with Rust function stubs:

```rust
#[pyfunction]
fn add(a: i64, b: i64) -> i64 {
    unimplemented!("This was generated from Python AST")
}

#[pyfunction]
fn greet(name: String) -> String {
    unimplemented!("This was generated from Python AST")
}
```

### Step 3: Implement Rust Logic

Edit `src/lib.rs` and replace `unimplemented!()` with actual implementations:

```rust
#[pyfunction]
fn add(a: i64, b: i64) -> i64 {
    a + b
}

#[pyfunction]
fn greet(name: String) -> String {
    format!("Hello {}", name)
}
```

### Step 4: Build the Module

For development (installs in current environment):

```bash
uv run maturin develop
```

Or using pip in the uv environment:
```bash
uv pip install -e .
```

For production (creates a wheel file):

```bash
uv run maturin build --release
```

### Step 5: Use in Python

```python
import arxlang  # Module name from Cargo.toml

result = arxlang.add(5, 3)
print(result)  # Output: 8

message = arxlang.greet("World")
print(message)  # Output: Hello World
```

## Project Structure

```
.
├── bindings_src.py      # Python function signatures (input)
├── gen_bindings.py      # AST parser and Rust code generator
├── src/
│   └── lib.rs          # Generated Rust bindings (output)
├── Cargo.toml          # Rust package configuration
├── pyproject.toml      # Python package configuration
├── main.py             # Example Python script
└── README.md           # This file
```

## Type Mappings

The generator automatically converts Python type hints to Rust types:

| Python Type | Rust Type |
|-------------|-----------|
| `int`       | `i64`     |
| `float`     | `f64`     |
| `str`       | `String`  |
| `bool`      | `bool`    |
| `None`      | `()`      |
| Others      | `PyObject`|

## Configuration

### Cargo.toml

- **Library name**: `arxlang` (change `name` under `[lib]`)
- **Crate type**: `cdylib` (required for Python extension)
- **PyO3 version**: 0.25.0

### pyproject.toml

- **Build system**: Maturin
- **Python version**: >=3.8

## Development Workflow

1. Add/modify function signatures in `bindings_src.py`
2. Run `uv run python gen_bindings.py` to generate Rust stubs
3. Implement Rust logic in `src/lib.rs`
4. Build with `uv run maturin develop` or `uv pip install -e .`
5. Test in Python using `uv run python main.py`
6. Repeat as needed

## How It Works

### Code Generation Process

1. **Parse Python AST**: The `gen_bindings.py` script parses `bindings_src.py` using Python's `ast` module
2. **Extract Functions**: Identifies all function definitions with their signatures
3. **Type Conversion**: Maps Python type hints to Rust types using the `PY_TO_RS` dictionary
4. **Generate Rust Code**: Creates PyO3-compatible Rust function stubs
5. **Register Functions**: Automatically adds functions to the PyO3 module

### Example Transformation

**Input** (`bindings_src.py`):
```python
def add(a: int, b: int) -> int:
    return a + b
```

**Output** (`src/lib.rs`):
```rust
#[pyfunction]
fn add(a: i64, b: i64) -> i64 {
    unimplemented!("This was generated from Python AST")
}
```

## Troubleshooting

### Module Not Found

Make sure you're using the correct module name from `Cargo.toml`:
```python
import arxlang  # Not 'mybindings' or 'Python'
```

### Build Errors

- Ensure Rust is installed: `rustc --version`
- Update Rust: `rustup update`
- Clean build: `cargo clean && uv run maturin develop`
- Reset environment: `rm -rf .venv && uv sync`

### Type Conversion Issues

If you need custom types, extend the `PY_TO_RS` dictionary in `gen_bindings.py`:

```python
PY_TO_RS = {
    # ... existing mappings
    "list": "Vec<PyObject>",
    "dict": "HashMap<String, PyObject>",
}
```

### Maturin Not Found

Add maturin as a dependency:
```bash
uv add --dev maturin
```

Or install it temporarily:
```bash
uv pip install maturin
```

## Extending the Generator

### Adding New Type Mappings

Edit the `PY_TO_RS` dictionary in `gen_bindings.py`:

```python
PY_TO_RS = {
    "int": "i64",
    "float": "f64",
    "str": "String",
    "bool": "bool",
    "None": "()",
    "List[int]": "Vec<i64>",  # Add custom mappings
}
```

### Supporting Classes

The current implementation supports only functions. To add class support, you would need to:
1. Parse `ast.ClassDef` nodes
2. Generate `#[pyclass]` structs
3. Add `#[pymethods]` blocks

## Performance Benefits

Using Rust for performance-critical operations can provide significant speedups:
- Numerical computations: 10-100x faster
- String processing: 5-50x faster
- Data structure operations: 2-20x faster

## Contributing

Contributions are welcome! Feel free to:
- Add more type mappings
- Improve error handling
- Add support for classes and methods
- Enhance documentation
- Add tests

## License


## Author


## Acknowledgments

- [PyO3](https://pyo3.rs/) - Rust bindings for Python
- [Maturin](https://www.maturin.rs/) - Build tool for PyO3 projects
- Python `ast` module - Abstract Syntax Tree parsing

## Resources

- [PyO3 Documentation](https://pyo3.rs/)
- [Maturin Guide](https://www.maturin.rs/)
- [Rust Book](https://doc.rust-lang.org/book/)
- [Python AST Module](https://docs.python.org/3/library/ast.html)
