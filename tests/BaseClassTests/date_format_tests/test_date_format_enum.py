from datetime import datetime

from ResSimpy.Nexus.NexusEnums.DateFormatEnum import DateFormat


def test_string_format_round_trip():
    """Check that every date format parses and formats its corresponding model date."""
    date = datetime(2024, 2, 29)
    timestamp = date.replace(hour=13, minute=45, second=8)
    cases = {
        DateFormat.DD_MM_YYYY: ('29/02/2024', date),
        DateFormat.MM_DD_YYYY: ('02/29/2024', date),
        DateFormat.DD_MMM_YYYY: (date.strftime('29 %b 2024'), date),
        DateFormat.DD_MM_YYYY_h_m_s: ('29/02/2024(13:45:08)', timestamp),
        DateFormat.MM_DD_YYYY_h_m_s: ('02/29/2024(13:45:08)', timestamp),
    }

    for date_format in DateFormat:
        text, expected = cases[date_format]
        assert datetime.strptime(text, date_format.string_format) == expected
        assert expected.strftime(date_format.string_format) == text
