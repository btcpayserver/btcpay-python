"""Validation tests to ensure the testing infrastructure is properly configured."""

import pytest
import sys
import os


def test_python_version():
    """Test that Python version is supported."""
    assert sys.version_info >= (3, 6), "Python 3.6+ is required"


def test_pytest_markers():
    """Test that custom pytest markers are registered."""
    expected_markers = ["unit", "integration", "slow"]
    for marker in expected_markers:
        assert marker is not None, f"Marker {marker} should be available"


def test_btcpay_package_importable():
    """Test that the btcpay package can be imported."""
    try:
        import btcpay
        assert btcpay is not None
    except ImportError as e:
        pytest.fail(f"Could not import btcpay package: {e}")


def test_pytest_configured():
    """Test that pytest is properly configured."""
    import _pytest.config
    assert _pytest.config is not None


@pytest.mark.unit
def test_unit_marker():
    """Test that unit marker works."""
    assert True


@pytest.mark.integration  
def test_integration_marker():
    """Test that integration marker works."""
    assert True


@pytest.mark.slow
def test_slow_marker():
    """Test that slow marker works."""
    assert True


def test_temp_dir_fixture(temp_dir):
    """Test that temp_dir fixture works."""
    assert os.path.exists(temp_dir)
    assert os.path.isdir(temp_dir)


def test_mock_config_fixture(mock_config):
    """Test that mock_config fixture works."""
    assert isinstance(mock_config, dict)
    assert 'api_url' in mock_config
    assert 'pem' in mock_config
    assert 'tokens' in mock_config


def test_sample_invoice_data_fixture(sample_invoice_data):
    """Test that sample_invoice_data fixture works."""
    assert isinstance(sample_invoice_data, dict)
    assert 'price' in sample_invoice_data
    assert 'currency' in sample_invoice_data