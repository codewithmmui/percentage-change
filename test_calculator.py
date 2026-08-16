from calculator import calculate

def test_sample():
    assert str(calculate('50', '60')) == '20.0'

if __name__ == '__main__':
    test_sample()
    print('test passed')
