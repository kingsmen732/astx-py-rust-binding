import ast

PY_TO_RS = {
    "int": "i64",
    "float": "f64",
    "str": "String",
    "bool": "bool",
    "None": "()",
}


def py_to_rust_type(py_type: str) -> str:
    return PY_TO_RS.get(py_type, "PyObject")


def gen_func(node: ast.FunctionDef) -> str:
    args = []
    for arg in node.args.args:
        ann = ast.unparse(arg.annotation) if arg.annotation else "PyObject"
        rs_type = py_to_rust_type(ann)
        args.append(f"{arg.arg}: {rs_type}")
    args_str = ", ".join(args)

    ret_ann = ast.unparse(node.returns) if node.returns else "None"
    ret_type = py_to_rust_type(ret_ann)

    return f"""
#[pyfunction]
fn {node.name}({args_str}) -> {ret_type} {{
    unimplemented!("This was generated from Python AST")
}}
"""


def generate_bindings(src: str) -> str:
    tree = ast.parse(src)
    funcs = [n for n in tree.body if isinstance(n, ast.FunctionDef)]
    func_defs = "\n".join(gen_func(f) for f in funcs)
    register_funcs = "".join(
        f"m.add_function(wrap_pyfunction!({f.name}, m)?)?;\n" for f in funcs
    )
    return f"""
        use pyo3::prelude::*;
        
        {func_defs}
        
        #[pymodule]
        fn arxlang(m: &Bound<'_, PyModule>) -> PyResult<()> {{
            {register_funcs}
            Ok(())
        }}
    """


if __name__ == "__main__":
    with open("bindings_src.py") as f:
        src = f.read()
    rs_code = generate_bindings(src)
    with open("src/lib.rs", "w") as out:
        out.write(rs_code)
    print("Generated src/lib.rs")
