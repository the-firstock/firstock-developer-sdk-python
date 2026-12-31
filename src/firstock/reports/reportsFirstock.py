"""
Reports API.

Dates are "YYYY-MM-DD" strings. Every method returns the API response as a
dictionary. Each report allows one request per minute and 8 per day (IST),
per user.
"""
from firstock.reports.functions import *


def accountSummary(userId, date):
    """Trade summary for the financial year as of a date."""
    return post_report(REPORTACCOUNTSUMMARY, userId, {"date": date})


def finSummary(userId, date):
    """Financial summary on a date, as a list of named values."""
    return post_report(REPORTFINSUMMARY, userId, {"date": date})


def ledger(userId, fromDate, toDate, dateType=None, includeMargin=None, segment=None):
    """
    Ledger entries between two dates.

    :param dateType: "effective" (default) or "voucher"
    :param includeMargin: Include margin entries (default True)
    :param segment: "ALL" (default), "CM" or "FO". Case sensitive.
    """
    return post_report(REPORTLEDGER, userId, {
        "fromDate": fromDate,
        "toDate": toDate,
        "dateType": dateType,
        "includeMargin": includeMargin,
        "segment": segment
    })


def reportTradeBook(userId, fromDate, toDate, segment=None):
    """
    Executed trades between two dates.

    Not the same as tradeBook, which belongs to the order APIs.

    :param segment: "All" (default), "CM" or "FO". Case sensitive.
    """
    return post_report(REPORTTRADEBOOK, userId, {
        "fromDate": fromDate,
        "toDate": toDate,
        "segment": segment
    })


def holdingStatement(userId, date):
    """Holdings as of a date."""
    return post_report(REPORTHOLDINGSTATEMENT, userId, {"date": date})


def positionStatement(userId, date):
    """Open derivative positions as of a date."""
    return post_report(REPORTPOSITIONSTATEMENT, userId, {"date": date})


def profitLoss(userId, fromDate, toDate, segment=None, type=None):
    """
    Profit and loss statement between two dates.

    :param segment: "CM" (default) or "FO". Case sensitive.
    :param type: "absolute" (default) or "indicative"
    """
    return post_report(REPORTPROFITLOSS, userId, {
        "fromDate": fromDate,
        "toDate": toDate,
        "segment": segment,
        "type": type
    })


def taxProfitLoss(userId, fromDate, toDate, segment=None):
    """
    Matched trades with intraday, short term and long term profit.

    :param segment: "CM" (default) or "FO". Case sensitive.
    """
    return post_report(REPORTTAXPROFITLOSS, userId, {
        "fromDate": fromDate,
        "toDate": toDate,
        "segment": segment
    })


def globalReport(userId, finYearStart, finYearEnd):
    """
    Full picture of one financial year.

    :param finYearStart: For example "2025"
    :param finYearEnd: The year after finYearStart, for example "2026"
    """
    return post_report(REPORTGLOBAL, userId, {
        "finYearStart": finYearStart,
        "finYearEnd": finYearEnd
    })


def dividends(userId, finYearStart, finYearEnd):
    """
    Dividends on holdings in a financial year.

    :param finYearStart: For example "2025"
    :param finYearEnd: The year after finYearStart, for example "2026"
    """
    return post_report(REPORTDIVIDENDS, userId, {
        "finYearStart": finYearStart,
        "finYearEnd": finYearEnd
    })


def contractNotes(userId, fromDate, toDate, page=None, limit=None, sortBy=None, sortOrder=None):
    """
    List contract notes between two dates, one page at a time.

    :param page: 1 or more (default 1)
    :param limit: 1 to 100 (default 20)
    :param sortBy: Only "tradingDate" is supported
    :param sortOrder: "asc" or "desc" (default)
    """
    return post_report(REPORTCONTRACTNOTES, userId, {
        "fromDate": fromDate,
        "toDate": toDate,
        "page": page,
        "limit": limit,
        "sortBy": sortBy,
        "sortOrder": sortOrder
    })


def contractNoteDownload(userId, documentName):
    """
    Download link for a contract note.

    :param documentName: documentName returned by contractNotes
    """
    return post_report(REPORTCONTRACTNOTEDOWNLOAD, userId, {"documentName": documentName})


def externalLedger(userId, fromDate, toDate):
    """Trades added from outside Firstock. Use "1900-01-01" to list everything."""
    return post_report(REPORTEXTERNALLEDGER, userId, {
        "fromDate": fromDate,
        "toDate": toDate
    })


def addExternalTrade(userId, isin, date, quantity, rate, tradeType, buySell):
    """
    Add one external trade.

    If the result is CHANGE_NOT_CONFIRMED or the request fails in transit,
    check externalLedger before sending again, to avoid a duplicate.

    :param quantity: Above 0, fractions allowed
    :param rate: Price per unit, above 0
    :param tradeType: How the holding was acquired, for example "IPO"
    :param buySell: "B" or "S"
    """
    return post_report(REPORTADDEXTERNALTRADE, userId, {
        "isin": isin,
        "date": date,
        "quantity": quantity,
        "rate": rate,
        "tradeType": tradeType,
        "buySell": buySell
    })


def deleteExternalTrade(userId, isin, date, quantity, rate, tradeType, buySell):
    """
    Delete one external trade. Send the same values used to add it.
    """
    return post_report(REPORTDELETEEXTERNALTRADE, userId, {
        "isin": isin,
        "date": date,
        "quantity": quantity,
        "rate": rate,
        "tradeType": tradeType,
        "buySell": buySell
    })
