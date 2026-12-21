from hash_verifier.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_a755f1():
    raw = [" cobalt ", "amber\n", "  ", "quartz"]
    assert process_data(raw) == ["cobalt", "amber", "quartz"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
