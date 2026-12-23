from len_xe import boarding_order


def test_default_scenario():
    app = [("07:05", "V512"), ("07:20", "V430"), ("08:00", "V601")]
    counter = [("07:05", "V108"), ("07:40", "V220"), ("09:10", "V305")]
    assert boarding_order(app, counter) == ["V512", "V108", "V430", "V220", "V601", "V305"]
    assert len(app) == 3
    assert len(counter) == 3


def test_one_source_empty():
    app = []
    counter = [("07:00", "V101"), ("07:30", "V102")]
    assert boarding_order(app, counter) == ["V101", "V102"]
    assert app == []
    assert len(counter) == 2

    app2 = [("08:00", "V501"), ("08:15", "V502")]
    counter2 = []
    assert boarding_order(app2, counter2) == ["V501", "V502"]
    assert len(app2) == 2
    assert counter2 == []


def test_both_empty():
    app = []
    counter = []
    assert boarding_order(app, counter) == []


def test_same_time_app_first():
    app = [("07:00", "V900"), ("08:00", "V800")]
    counter = [("07:00", "V100"), ("08:00", "V200")]
    assert boarding_order(app, counter) == ["V900", "V100", "V800", "V200"]


def test_counter_has_remaining_tickets():
    app = [("07:00", "V501")]
    counter = [("07:10", "V101"), ("07:20", "V102"), ("07:30", "V103")]
    assert boarding_order(app, counter) == ["V501", "V101", "V102", "V103"]
    assert len(app) == 1
    assert len(counter) == 3


def test_app_has_remaining_tickets():
    app = [("07:10", "V501"), ("07:20", "V502"), ("07:30", "V503")]
    counter = [("07:00", "V101")]
    assert boarding_order(app, counter) == ["V101", "V501", "V502", "V503"]
    assert len(app) == 3
    assert len(counter) == 1
