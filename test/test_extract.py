import pytest
import requests
import json

from src.extract import check_connection,hash_value,add_surrogate_key
from src.supabase_helper import get_client
from unittest.mock import patch,Mock,MagicMock

@patch("requests.get")
def test_connection(mock_api) :

    mock_response=Mock()
    mock_response.status_code=200

    mock_api.return_value = mock_response

    result = check_connection("gooogle.com")

    assert result == True

@patch("src.supabase_helper.create_client")
def test_get_client_success(mock):

    mock.return_value = "connected"

    result = get_client("fake_url", "fake_key")

    assert result == "connected"

def test_hash() :

    #arrange
    string_val='Pikapika'
    int_val=1923

    #act assert
    assert isinstance(hash_value('string_val'),str)
    assert hash_value(int_val) == None

def test_add_surrogate_key() :

    #arrange
    ls_test={'Infogempa':{'gempa' : [{'Jam':"seven ockoloko", 'Coordinates' : '523.12', "Magnitude" : '5.9'},{'Jam':"Tujuh", 'Coordinates' : '12.33', "Magnitude" : '1.9'}]}}

    #act
    result=add_surrogate_key(ls_test)

    #assert
    assert len(result)> 0
    assert 'id' in result[0].keys()
    assert result[0].get('id') != None

