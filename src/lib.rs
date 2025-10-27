
use pyo3::prelude::*;


#[pyfunction]
fn add(a: i64, b: i64) -> i64 {
    unimplemented!("This was generated from Python AST")
}


#[pyfunction]
fn greet(name: String) -> String {
    unimplemented!("This was generated from Python AST")
}


#[pymodule]
fn mybindings(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(add, m)?)?;
    m.add_function(wrap_pyfunction!(greet, m)?)?;
    Ok(())
}
