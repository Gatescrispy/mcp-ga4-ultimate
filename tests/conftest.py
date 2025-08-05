"""Test configuration and fixtures for MCP GA4 Ultimate"""

import pytest
import os
from unittest.mock import Mock, patch
from mcp_ga4_ultimate.server import MCPGoogleAnalytics4Ultimate

@pytest.fixture
def mock_credentials():
    """Mock Google Analytics credentials"""
    with patch('google.oauth2.service_account.Credentials.from_service_account_file') as mock_creds:
        mock_creds.return_value = Mock()
        yield mock_creds

@pytest.fixture
def mock_analytics_client():
    """Mock Google Analytics Data client"""
    with patch('google.analytics.data_v1beta.BetaAnalyticsDataClient') as mock_client:
        yield mock_client

@pytest.fixture
def mock_admin_client():
    """Mock Google Analytics Admin client"""
    with patch('google.analytics.admin_v1beta.AnalyticsAdminServiceClient') as mock_client:
        yield mock_client

@pytest.fixture
def test_server(mock_credentials, mock_analytics_client, mock_admin_client):
    """Test server instance with mocked dependencies"""
    # Set test environment variables
    os.environ['GOOGLE_ANALYTICS_PROPERTY_ID'] = 'test-property-123'
    os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = '/fake/path/credentials.json'
    
    server = MCPGoogleAnalytics4Ultimate(
        credentials_path='/fake/path/credentials.json',
        property_id='test-property-123'
    )
    
    return server

@pytest.fixture
def sample_report_response():
    """Sample GA4 report response"""
    return {
        'rows': [
            {
                'dimensionValues': [{'value': '/'}],
                'metricValues': [
                    {'value': '1000'},
                    {'value': '500'},
                    {'value': '2.5'}
                ]
            }
        ],
        'rowCount': 1
    }