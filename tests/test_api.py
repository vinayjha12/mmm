import pytest
import requests

# ==================== GLOBAL CONFIGURATION ====================
BASE_URL = "https://devsfit.vvdntech.com/api-node/testcases"

COMMON_HEADERS = {}

# ==================== TEST FUNCTIONS ====================
def test_tc001_get_testcases_based_on_project():
    """Test ID: TC001, Name: unnamed, Expected: 200 status code"""
    url = "/testcases/getTestCasesBasedOnProject"
    headers = {
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 200

def test_tc002_get_testcases_based_on_project():
    """Test ID: TC002, Name: unnamed, Expected: 200 status code"""
    url = "/testcases/getTestCasesBasedOnProject"
    headers = {
        **COMMON_HEADERS,
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 200

def test_tc003_get_test_cases_based_on_project():
    """Test ID: TC003, Name: unnamed, Expected: 200 status code"""
    url = "/testcases/getTestCasesBasedOnProject"
    headers = {
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 200

def test_tc004_get_testcases_based_on_project():
    """Test ID: TC004, Name: unnamed, Expected: 200 status code"""
    url = "/testcases/getTestCasesBasedOnProject"
    headers = {
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 200

def test_tc005_get_testcases_based_on_project():
    """Test ID: TC005, Name: unnamed, Expected: 200 status code"""
    url = "/testcases/getTestCasesBasedOnProject"
    headers = {
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 200

def test_tc006_get_test_cases():
    """Test ID: TC006, Name: unnamed, Expected: 200 status code"""
    url = "/api/v2/test_cases"
    headers = {
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 200
    assert 'success' in response.text
    assert 'message' in response.text
    assert 'data' in response.text

def test_tc007_get_test_cases():
    """Test ID: TC007, Name: unnamed, Expected: 200 status code"""
    url = "/api/v2/test_cases"
    headers = {
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 200
    assert 'success' in response.text
    assert 'message' in response.text

def test_tc008_get_test_cases():
    """Test ID: TC008, Name: unnamed, Expected: 200 status code"""
    url = "/api/v2/test_cases"
    headers = {
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 200
    assert 'success' in response.text
    assert 'message' in response.text

def test_tc009_get_test_cases():
    """Test ID: TC009, Name: unnamed, Expected: 200 status code"""
    url = "/api/v2/test_cases"
    headers = {
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 200

def test_tc010_get_path():
    """Test ID: TC010, Name: unnamed, Expected: 200 status code"""
    url = "/api/v2/path"
    headers = {
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 200
    assert 'success' in response.text
    assert 'message' in response.text

def test_tc011_get_path():
    """Test ID: TC011, Name: unnamed, Expected: 200 status code"""
    url = "/api/v2/path"
    headers = {
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 200
    assert 'success' in response.text
    assert 'message' in response.text

def test_tc012_get_path():
    """Test ID: TC012
    Name: unnamed
    Expected: 200 status code
    """
    url = "/api/v2/path"
    headers = {
        **COMMON_HEADERS,
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 200
    assert 'success' in response.text
    assert 'message' in response.text

def test_tc013_get_path():
    """Test ID: TC013, Name: unnamed, Expected: 200 status code"""
    url = "/api/v2/path"
    headers = {
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 200
    assert 'success' in response.text
    assert 'message' in response.text