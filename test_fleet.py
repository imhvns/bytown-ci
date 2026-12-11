from fleet import SEED, mgmt_port, uptime_percent


def test_seed_is_yours():
    assert SEED == 15


def test_port_of_device_3():
    assert mgmt_port(3) == 9153


def test_uptime_all_up():
    assert uptime_percent(10, 10) == 100.0


def test_uptime_rounding():
    assert uptime_percent(1, 3) == 33.3


def test_uptime_no_devices():
    assert uptime_percent(0, 0) == 0.0
