import pytest
import requests
import json

from src.extract import check_connection, parse_response, hash_value
from unittest.mock import patch,Mock,MagicMock

@patch("requests.get")
def test_connection(mock_api) :

    mock_response=Mock()
    mock_response.status_code=200

    mock_api.return_value = mock_response

    result = check_connection("gooogle.com")

    assert result == True

def test_parse_response():

    dict_val={
    "Infogempa": {
        "gempa": [
            {
                "Tanggal": "12 Des 2026",
                "Jam": "09:05:55 WIB",
                "DateTime": "2026-12-12T02:05:55+00:00",
                "Coordinates": "-8.18,118.47",
                "Lintang": "8.18 LS",
                "Bujur": "118.47 BT",
                "Magnitude": "3.8",
                "Kedalaman": "10 km",
                "Wilayah": "Pusat gempa berada di laut 39 km utara Dompu",
                "Dirasakan": "III Bima"
            }]}}

    result=parse_response(dict_val)
    
    assert result.shape[1] == 10 #test number of columns
    assert result.shape[0] == 1 #test number of row

def test_hash() :

    string_val='Pikapika'
    int_val=1923
    assert isinstance(hash_value('string_val'),str)
    assert hash_value(int_val) == None 