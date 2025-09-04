import os
import tempfile
import pytest
from unittest.mock import Mock, MagicMock


@pytest.fixture
def temp_dir():
    """Create a temporary directory for tests."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield tmpdir


@pytest.fixture
def mock_config():
    """Provide a mock configuration object."""
    config = {
        'api_url': 'https://testnet.demo.btcpayserver.org',
        'pem': 'test_private_key',
        'tokens': {'merchant': 'test_token'}
    }
    return config


@pytest.fixture
def mock_requests():
    """Provide a mock requests object."""
    mock = Mock()
    mock.post.return_value.json.return_value = {'status': 'success'}
    mock.post.return_value.status_code = 200
    mock.get.return_value.json.return_value = {'status': 'success'}
    mock.get.return_value.status_code = 200
    return mock


@pytest.fixture
def sample_invoice_data():
    """Provide sample invoice data for testing."""
    return {
        'price': 10.0,
        'currency': 'USD',
        'orderId': 'test_order_123',
        'notificationURL': 'https://example.com/webhook'
    }


@pytest.fixture
def mock_btcpay_client():
    """Provide a mock BTCPay client instance."""
    client = MagicMock()
    client.create_invoice.return_value = {
        'id': 'test_invoice_id',
        'url': 'https://testnet.demo.btcpayserver.org/invoice?id=test_invoice_id',
        'status': 'new'
    }
    client.get_invoice.return_value = {
        'id': 'test_invoice_id',
        'status': 'paid'
    }
    return client


@pytest.fixture
def env_vars(monkeypatch):
    """Set up environment variables for testing."""
    monkeypatch.setenv('BTCPAY_HOST', 'https://testnet.demo.btcpayserver.org')
    monkeypatch.setenv('BTCPAY_PRIVATE_KEY', 'test_private_key')
    monkeypatch.setenv('BTCPAY_MERCHANT_TOKEN', 'test_merchant_token')