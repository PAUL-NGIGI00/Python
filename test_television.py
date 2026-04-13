from television import Television

def test_init__():
    """Tests the __init__ method of the Television class."""
    tv = Television()
    assert tv.is_on is False
    assert tv.muted is False
    assert tv.channel == 0
    assert tv.volume == 0
    

def test_power_on():
    """Tests turning the television on."""
    tv = Television()
    tv.power()
    assert tv.is_on is True

def test_power_off():
    """Tests turning the television off."""
    tv = Television()
    tv.power()  
    tv.power()
    assert tv.is_on is False

def test_mute_on():
    """Tests muting the television."""
    tv = Television()
    tv.power()
    tv.mute()
    assert tv.muted is True

def test_mute_off():
    """Tests unmuting the television."""
    tv = Television()
    tv.power()
    tv.mute()  
    tv.mute()
    assert tv.muted is False

def test_channel_up():
    """Tests increasing the channel."""
    tv = Television()
    tv.power()
    tv.channel_up()
    assert tv.channel == 1

def test_channel_up_from_max():
    """Tests wrapping around from the maximum channel (assuming a max)."""
    tv = Television()
    tv.power()
    tv.channel = 99  
    tv.channel_up()
    assert tv.channel == 0

def test_channel_down():
    """Tests decreasing the channel."""
    tv = Television()
    tv.power()
    tv.channel = 5
    tv.channel_down()
    assert tv.channel == 4

def test_channel_down_from_min():
    """Tests wrapping around from the minimum channel (0)."""
    tv = Television()
    tv.power()
    tv.channel_down()
    assert tv.channel == 99  

def test_volume_up():
    """Tests increasing the volume."""
    tv = Television()
    tv.power()
    tv.volume_up()
    assert tv.volume == 1

def test_volume_up_at_max():
    """Tests volume does not exceed the maximum (assuming a max)."""
    tv = Television()
    tv.power()
    tv.volume = 99 
    tv.volume_up()
    assert tv.volume == 99

def test_volume_down():
    """Tests decreasing the volume."""
    tv = Television()
    tv.power()
    tv.volume = 5
    tv.volume_down()
    assert tv.volume == 4

def test_volume_down_at_min():
    """Tests volume does not go below the minimum (0)."""
    tv = Television()
    tv.power()
    tv.volume_down()
    assert tv.volume == 0