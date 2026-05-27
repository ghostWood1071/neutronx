from neutronx.result import Result


def test_result_success():
    r = Result.success(1)
    assert r.ok
    assert r.unwrap() == 1


def test_result_map():
    r = Result.success(2).map(lambda x: x + 1)
    assert r.unwrap() == 3
