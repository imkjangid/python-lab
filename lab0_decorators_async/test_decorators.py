import pytest

from decorators_typed import (
    fetch_user_profile,
    retry_on_failure,
    stream_db_rows
)

def test_log_execution_time() -> None:
    assert fetch_user_profile.__name__ == "fetch_user_profile"
    assert fetch_user_profile.__doc__ == "Fetch a mock user profile by ID."
    
def test_fetch_user_profile() -> None:
    attempts = 0
    
    @retry_on_failure(max_attempts=3)
    def flaky_service() -> str:
        nonlocal attempts
        attempts += 1
        if attempts < 3:
            raise ConnectionError(f"Temporary error on attempt {attempts}.")
        
        return "OK"
    
    assert flaky_service() == "OK"
    assert attempts == 3
    
def test_retry_on_failure() -> None:
    attempts = 0
    
    @retry_on_failure(max_attempts=2)
    def always_failing_service() -> str:
        nonlocal attempts
        attempts += 1
        raise ValueError(f"Fatal failure {attempts}.")
    
    with pytest.raises(ValueError, match="Fatal failure 2"):
        always_failing_service()
    
    assert attempts == 2
    
def test_stream_db_rows(capsys: pytest.CaptureFixture[str]) -> None:
    rows_stream = stream_db_rows()
    
    first_pass = list(rows_stream) 
    second_pass = list(rows_stream)
    
    captured = capsys.readouterr()
    assert "OPEN_CONNECTION" in captured.out
    assert "CLOSE_CONNECTION" in captured.out
    assert captured.out.count("OPEN_CONNECTION") == 1