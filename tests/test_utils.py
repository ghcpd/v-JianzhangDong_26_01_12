from app import utils


def test_write_and_read(tmp_path):
    p = tmp_path / "foo.txt"
    utils.write_file(str(p), "hello")
    assert utils.read_file(str(p)) == "hello"
