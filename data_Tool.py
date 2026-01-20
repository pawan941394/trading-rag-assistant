import pandas as pd
from agno.tools import tool
from typing import Optional

# CSV file paths
HOLDINGS_FILE = "holdings.csv"
TRADES_FILE = "trades.csv"


# ===================== HOLDINGS TOOLS =====================

@tool
def get_all_holdings(limit: int = 100) -> str:
    """
    Get all holdings from the holdings.csv file.
    
    Args:
        limit: Maximum number of records to return (default 100)
    
    Returns:
        Holdings data as string
    """
    try:
        df = pd.read_csv(HOLDINGS_FILE)
        return df.head(limit).to_string()
    except Exception as e:
        return f"Error reading holdings: {str(e)}"


@tool
def get_holdings_by_portfolio(portfolio_name: str) -> str:
    """
    Get holdings filtered by portfolio name.
    
    Args:
        portfolio_name: Name of the portfolio (e.g., 'Garfield', 'Heather', 'MNC Investment Fund')
    
    Returns:
        Filtered holdings data
    """
    try:
        df = pd.read_csv(HOLDINGS_FILE)
        filtered = df[df['PortfolioName'].str.contains(portfolio_name, case=False, na=False)]
        if filtered.empty:
            return f"No holdings found for portfolio: {portfolio_name}"
        return filtered.to_string()
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def get_holdings_by_security(security_name: str) -> str:
    """
    Get holdings filtered by security name/ticker.
    
    Args:
        security_name: Security name or ticker (e.g., 'MSFT', 'AA', 'SAP GR')
    
    Returns:
        Filtered holdings data
    """
    try:
        df = pd.read_csv(HOLDINGS_FILE)
        filtered = df[df['SecName'].str.contains(security_name, case=False, na=False)]
        if filtered.empty:
            return f"No holdings found for security: {security_name}"
        return filtered.to_string()
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def get_holdings_by_security_type(security_type: str) -> str:
    """
    Get holdings filtered by security type.
    
    Args:
        security_type: Type of security (e.g., 'Equity', 'Bond', 'AssetBacked')
    
    Returns:
        Filtered holdings data
    """
    try:
        df = pd.read_csv(HOLDINGS_FILE)
        filtered = df[df['SecurityTypeName'].str.contains(security_type, case=False, na=False)]
        if filtered.empty:
            return f"No holdings found for security type: {security_type}"
        return filtered.to_string()
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def get_holdings_summary() -> str:
    """
    Get a summary of all holdings including total count, unique portfolios, 
    unique securities, and security type breakdown.
    
    Returns:
        Summary statistics of holdings
    """
    try:
        df = pd.read_csv(HOLDINGS_FILE)
        summary = {
            "Total Holdings": len(df),
            "Unique Portfolios": df['PortfolioName'].nunique(),
            "Unique Securities": df['SecName'].nunique(),
            "Security Types": df['SecurityTypeName'].value_counts().to_dict(),
            "Portfolios": df['PortfolioName'].unique().tolist()[:20],  # First 20
            "Total Market Value (Base)": df['MV_Base'].sum()
        }
        return str(summary)
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def get_top_holdings_by_value(top_n: int = 10) -> str:
    """
    Get top N holdings by market value (MV_Base).
    
    Args:
        top_n: Number of top holdings to return (default 10)
    
    Returns:
        Top holdings sorted by market value
    """
    try:
        df = pd.read_csv(HOLDINGS_FILE)
        top_holdings = df.nlargest(top_n, 'MV_Base')[['PortfolioName', 'SecName', 'SecurityTypeName', 'Qty', 'Price', 'MV_Base']]
        return top_holdings.to_string()
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def get_holdings_pnl(portfolio_name: Optional[str] = None) -> str:
    """
    Get P&L (Profit and Loss) data for holdings.
    
    Args:
        portfolio_name: Optional portfolio name to filter by
    
    Returns:
        P&L data including DTD, MTD, QTD, YTD
    """
    try:
        df = pd.read_csv(HOLDINGS_FILE)
        if portfolio_name:
            df = df[df['PortfolioName'].str.contains(portfolio_name, case=False, na=False)]
        
        pnl_cols = ['PortfolioName', 'SecName', 'PL_DTD', 'PL_MTD', 'PL_QTD', 'PL_YTD']
        return df[pnl_cols].to_string()
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def get_fund_performance_ytd() -> str:
    """
    Get fund/portfolio performance ranked by Yearly Profit and Loss (PL_YTD).
    Shows which funds performed better based on YTD P&L.
    
    Returns:
        Funds ranked by YTD P&L from best to worst performing
    """
    try:
        df = pd.read_csv(HOLDINGS_FILE)
        
        # Group by PortfolioName and sum all P&L columns
        fund_pnl = df.groupby('PortfolioName').agg({
            'PL_DTD': 'sum',
            'PL_MTD': 'sum', 
            'PL_QTD': 'sum',
            'PL_YTD': 'sum',
            'MV_Base': 'sum'
        }).reset_index()
        
        # Sort by YTD P&L descending (best performers first)
        fund_pnl = fund_pnl.sort_values('PL_YTD', ascending=False)
        
        # Add rank column
        fund_pnl['Rank'] = range(1, len(fund_pnl) + 1)
        
        # Reorder columns
        fund_pnl = fund_pnl[['Rank', 'PortfolioName', 'PL_YTD', 'PL_QTD', 'PL_MTD', 'PL_DTD', 'MV_Base']]
        
        result = "=== FUND PERFORMANCE RANKING (by Yearly P&L) ===\n\n"
        result += fund_pnl.to_string(index=False)
        result += f"\n\n--- Summary ---\n"
        result += f"Best Performer: {fund_pnl.iloc[0]['PortfolioName']} (YTD P&L: {fund_pnl.iloc[0]['PL_YTD']:,.2f})\n"
        result += f"Worst Performer: {fund_pnl.iloc[-1]['PortfolioName']} (YTD P&L: {fund_pnl.iloc[-1]['PL_YTD']:,.2f})\n"
        result += f"Total Funds: {len(fund_pnl)}"
        
        return result
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def get_fund_performance_mtd() -> str:
    """
    Get fund/portfolio performance ranked by Monthly Profit and Loss (PL_MTD).
    Shows which funds performed better this month.
    
    Returns:
        Funds ranked by MTD P&L from best to worst performing
    """
    try:
        df = pd.read_csv(HOLDINGS_FILE)
        
        fund_pnl = df.groupby('PortfolioName').agg({
            'PL_MTD': 'sum',
            'PL_DTD': 'sum',
            'MV_Base': 'sum'
        }).reset_index()
        
        fund_pnl = fund_pnl.sort_values('PL_MTD', ascending=False)
        fund_pnl['Rank'] = range(1, len(fund_pnl) + 1)
        fund_pnl = fund_pnl[['Rank', 'PortfolioName', 'PL_MTD', 'PL_DTD', 'MV_Base']]
        
        result = "=== FUND PERFORMANCE RANKING (by Monthly P&L) ===\n\n"
        result += fund_pnl.to_string(index=False)
        
        return result
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def get_fund_performance_qtd() -> str:
    """
    Get fund/portfolio performance ranked by Quarterly Profit and Loss (PL_QTD).
    Shows which funds performed better this quarter.
    
    Returns:
        Funds ranked by QTD P&L from best to worst performing
    """
    try:
        df = pd.read_csv(HOLDINGS_FILE)
        
        fund_pnl = df.groupby('PortfolioName').agg({
            'PL_QTD': 'sum',
            'PL_MTD': 'sum',
            'PL_DTD': 'sum',
            'MV_Base': 'sum'
        }).reset_index()
        
        fund_pnl = fund_pnl.sort_values('PL_QTD', ascending=False)
        fund_pnl['Rank'] = range(1, len(fund_pnl) + 1)
        fund_pnl = fund_pnl[['Rank', 'PortfolioName', 'PL_QTD', 'PL_MTD', 'PL_DTD', 'MV_Base']]
        
        result = "=== FUND PERFORMANCE RANKING (by Quarterly P&L) ===\n\n"
        result += fund_pnl.to_string(index=False)
        
        return result
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def get_top_performing_funds(top_n: int = 10, period: str = "YTD") -> str:
    """
    Get top N performing funds based on P&L for a specific period.
    
    Args:
        top_n: Number of top funds to return (default 10)
        period: P&L period - 'YTD' (yearly), 'QTD' (quarterly), 'MTD' (monthly), 'DTD' (daily)
    
    Returns:
        Top performing funds for the specified period
    """
    try:
        df = pd.read_csv(HOLDINGS_FILE)
        
        period_col = f'PL_{period.upper()}'
        if period_col not in df.columns:
            return f"Invalid period. Use: YTD, QTD, MTD, or DTD"
        
        fund_pnl = df.groupby('PortfolioName').agg({
            period_col: 'sum',
            'MV_Base': 'sum'
        }).reset_index()
        
        top_funds = fund_pnl.nlargest(top_n, period_col)
        top_funds['Rank'] = range(1, len(top_funds) + 1)
        top_funds = top_funds[['Rank', 'PortfolioName', period_col, 'MV_Base']]
        
        result = f"=== TOP {top_n} PERFORMING FUNDS ({period.upper()} P&L) ===\n\n"
        result += top_funds.to_string(index=False)
        
        return result
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def get_worst_performing_funds(bottom_n: int = 10, period: str = "YTD") -> str:
    """
    Get bottom N (worst) performing funds based on P&L for a specific period.
    
    Args:
        bottom_n: Number of worst funds to return (default 10)
        period: P&L period - 'YTD' (yearly), 'QTD' (quarterly), 'MTD' (monthly), 'DTD' (daily)
    
    Returns:
        Worst performing funds for the specified period
    """
    try:
        df = pd.read_csv(HOLDINGS_FILE)
        
        period_col = f'PL_{period.upper()}'
        if period_col not in df.columns:
            return f"Invalid period. Use: YTD, QTD, MTD, or DTD"
        
        fund_pnl = df.groupby('PortfolioName').agg({
            period_col: 'sum',
            'MV_Base': 'sum'
        }).reset_index()
        
        worst_funds = fund_pnl.nsmallest(bottom_n, period_col)
        worst_funds['Rank'] = range(1, len(worst_funds) + 1)
        worst_funds = worst_funds[['Rank', 'PortfolioName', period_col, 'MV_Base']]
        
        result = f"=== BOTTOM {bottom_n} PERFORMING FUNDS ({period.upper()} P&L) ===\n\n"
        result += worst_funds.to_string(index=False)
        
        return result
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def compare_fund_performance(fund1: str, fund2: str) -> str:
    """
    Compare performance of two funds/portfolios.
    
    Args:
        fund1: First portfolio/fund name
        fund2: Second portfolio/fund name
    
    Returns:
        Comparison of both funds' P&L and market value
    """
    try:
        df = pd.read_csv(HOLDINGS_FILE)
        
        fund1_data = df[df['PortfolioName'].str.contains(fund1, case=False, na=False)]
        fund2_data = df[df['PortfolioName'].str.contains(fund2, case=False, na=False)]
        
        if fund1_data.empty:
            return f"Fund '{fund1}' not found"
        if fund2_data.empty:
            return f"Fund '{fund2}' not found"
        
        fund1_summary = {
            'Portfolio': fund1_data['PortfolioName'].iloc[0],
            'Total Holdings': len(fund1_data),
            'Market Value': fund1_data['MV_Base'].sum(),
            'PL_DTD': fund1_data['PL_DTD'].sum(),
            'PL_MTD': fund1_data['PL_MTD'].sum(),
            'PL_QTD': fund1_data['PL_QTD'].sum(),
            'PL_YTD': fund1_data['PL_YTD'].sum()
        }
        
        fund2_summary = {
            'Portfolio': fund2_data['PortfolioName'].iloc[0],
            'Total Holdings': len(fund2_data),
            'Market Value': fund2_data['MV_Base'].sum(),
            'PL_DTD': fund2_data['PL_DTD'].sum(),
            'PL_MTD': fund2_data['PL_MTD'].sum(),
            'PL_QTD': fund2_data['PL_QTD'].sum(),
            'PL_YTD': fund2_data['PL_YTD'].sum()
        }
        
        result = f"=== FUND COMPARISON ===\n\n"
        result += f"Fund 1: {fund1_summary['Portfolio']}\n"
        result += f"  Holdings: {fund1_summary['Total Holdings']}\n"
        result += f"  Market Value: {fund1_summary['Market Value']:,.2f}\n"
        result += f"  YTD P&L: {fund1_summary['PL_YTD']:,.2f}\n"
        result += f"  QTD P&L: {fund1_summary['PL_QTD']:,.2f}\n"
        result += f"  MTD P&L: {fund1_summary['PL_MTD']:,.2f}\n"
        result += f"  DTD P&L: {fund1_summary['PL_DTD']:,.2f}\n\n"
        
        result += f"Fund 2: {fund2_summary['Portfolio']}\n"
        result += f"  Holdings: {fund2_summary['Total Holdings']}\n"
        result += f"  Market Value: {fund2_summary['Market Value']:,.2f}\n"
        result += f"  YTD P&L: {fund2_summary['PL_YTD']:,.2f}\n"
        result += f"  QTD P&L: {fund2_summary['PL_QTD']:,.2f}\n"
        result += f"  MTD P&L: {fund2_summary['PL_MTD']:,.2f}\n"
        result += f"  DTD P&L: {fund2_summary['PL_DTD']:,.2f}\n\n"
        
        # Winner
        if fund1_summary['PL_YTD'] > fund2_summary['PL_YTD']:
            result += f"--- Winner (YTD): {fund1_summary['Portfolio']} ---"
        else:
            result += f"--- Winner (YTD): {fund2_summary['Portfolio']} ---"
        
        return result
    except Exception as e:
        return f"Error: {str(e)}"


# ===================== TRADES TOOLS =====================

@tool
def get_all_trades(limit: int = 100) -> str:
    """
    Get all trades from the trades.csv file.
    
    Args:
        limit: Maximum number of records to return (default 100)
    
    Returns:
        Trades data as string
    """
    try:
        df = pd.read_csv(TRADES_FILE)
        return df.head(limit).to_string()
    except Exception as e:
        return f"Error reading trades: {str(e)}"


@tool
def get_trades_by_type(trade_type: str) -> str:
    """
    Get trades filtered by trade type (Buy/Sell).
    
    Args:
        trade_type: Type of trade ('Buy' or 'Sell')
    
    Returns:
        Filtered trades data
    """
    try:
        df = pd.read_csv(TRADES_FILE)
        filtered = df[df['TradeTypeName'].str.contains(trade_type, case=False, na=False)]
        if filtered.empty:
            return f"No trades found for type: {trade_type}"
        return filtered.to_string()
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def get_trades_by_security(security_name: str) -> str:
    """
    Get trades filtered by security name/ticker.
    
    Args:
        security_name: Security name or ticker (e.g., 'MSFT', 'AA', 'META')
    
    Returns:
        Filtered trades data
    """
    try:
        df = pd.read_csv(TRADES_FILE)
        filtered = df[(df['Name'].str.contains(security_name, case=False, na=False)) | 
                      (df['Ticker'].fillna('').str.contains(security_name, case=False))]
        if filtered.empty:
            return f"No trades found for security: {security_name}"
        return filtered.to_string()
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def get_trades_by_portfolio(portfolio_name: str) -> str:
    """
    Get trades filtered by portfolio name.
    
    Args:
        portfolio_name: Name of the portfolio (e.g., 'HoldCo 1', 'ClientA')
    
    Returns:
        Filtered trades data
    """
    try:
        df = pd.read_csv(TRADES_FILE)
        filtered = df[df['PortfolioName'].str.contains(portfolio_name, case=False, na=False)]
        if filtered.empty:
            return f"No trades found for portfolio: {portfolio_name}"
        return filtered.to_string()
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def get_trades_by_security_type(security_type: str) -> str:
    """
    Get trades filtered by security type.
    
    Args:
        security_type: Type of security (e.g., 'Equity', 'Bond', 'Option', 'FX Forward')
    
    Returns:
        Filtered trades data
    """
    try:
        df = pd.read_csv(TRADES_FILE)
        filtered = df[df['SecurityType'].str.contains(security_type, case=False, na=False)]
        if filtered.empty:
            return f"No trades found for security type: {security_type}"
        return filtered.to_string()
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def get_trades_summary() -> str:
    """
    Get a summary of all trades including total count, buy/sell breakdown,
    unique securities, and portfolio distribution.
    
    Returns:
        Summary statistics of trades
    """
    try:
        df = pd.read_csv(TRADES_FILE)
        summary = {
            "Total Trades": len(df),
            "Trade Types": df['TradeTypeName'].value_counts().to_dict(),
            "Security Types": df['SecurityType'].value_counts().to_dict(),
            "Unique Securities": df['Name'].nunique(),
            "Unique Portfolios": df['PortfolioName'].nunique(),
            "Total Principal": df['Principal'].sum(),
            "Total Cash": df['TotalCash'].sum()
        }
        return str(summary)
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def get_top_trades_by_value(top_n: int = 10) -> str:
    """
    Get top N trades by principal value.
    
    Args:
        top_n: Number of top trades to return (default 10)
    
    Returns:
        Top trades sorted by principal value
    """
    try:
        df = pd.read_csv(TRADES_FILE)
        top_trades = df.nlargest(top_n, 'Principal')[['TradeTypeName', 'Name', 'Ticker', 'SecurityType', 'Quantity', 'Price', 'Principal', 'PortfolioName']]
        return top_trades.to_string()
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def get_trades_by_counterparty(counterparty: str) -> str:
    """
    Get trades filtered by counterparty.
    
    Args:
        counterparty: Name of counterparty (e.g., 'ABGS', 'JPHQ', 'GSCO')
    
    Returns:
        Filtered trades data
    """
    try:
        df = pd.read_csv(TRADES_FILE)
        filtered = df[df['Counterparty'].str.contains(counterparty, case=False, na=False)]
        if filtered.empty:
            return f"No trades found for counterparty: {counterparty}"
        return filtered.to_string()
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def get_trades_by_custodian(custodian: str) -> str:
    """
    Get trades filtered by custodian name.
    
    Args:
        custodian: Name of custodian (e.g., 'JP MORGAN', 'Goldman Sachs', 'CITIGROUP')
    
    Returns:
        Filtered trades data
    """
    try:
        df = pd.read_csv(TRADES_FILE)
        filtered = df[df['CustodianName'].str.contains(custodian, case=False, na=False)]
        if filtered.empty:
            return f"No trades found for custodian: {custodian}"
        return filtered.to_string()
    except Exception as e:
        return f"Error: {str(e)}"


# ===================== COMBINED ANALYTICS TOOLS =====================

@tool
def search_by_ticker(ticker: str) -> str:
    """
    Search both holdings and trades by ticker/security name.
    
    Args:
        ticker: Ticker or security name to search
    
    Returns:
        Combined results from both holdings and trades
    """
    try:
        holdings_df = pd.read_csv(HOLDINGS_FILE)
        trades_df = pd.read_csv(TRADES_FILE)
        
        holdings_result = holdings_df[holdings_df['SecName'].str.contains(ticker, case=False, na=False)]
        trades_result = trades_df[(trades_df['Name'].str.contains(ticker, case=False, na=False)) | 
                                   (trades_df['Ticker'].fillna('').str.contains(ticker, case=False))]
        
        result = f"=== HOLDINGS for {ticker} ===\n"
        result += holdings_result.to_string() if not holdings_result.empty else "No holdings found\n"
        result += f"\n\n=== TRADES for {ticker} ===\n"
        result += trades_result.to_string() if not trades_result.empty else "No trades found"
        
        return result
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def get_portfolio_overview(portfolio_name: str) -> str:
    """
    Get complete overview of a portfolio including holdings and trades.
    
    Args:
        portfolio_name: Name of the portfolio
    
    Returns:
        Complete portfolio overview
    """
    try:
        holdings_df = pd.read_csv(HOLDINGS_FILE)
        trades_df = pd.read_csv(TRADES_FILE)
        
        portfolio_holdings = holdings_df[holdings_df['PortfolioName'].str.contains(portfolio_name, case=False, na=False)]
        portfolio_trades = trades_df[trades_df['PortfolioName'].str.contains(portfolio_name, case=False, na=False)]
        
        result = f"=== PORTFOLIO OVERVIEW: {portfolio_name} ===\n\n"
        
        # Holdings Summary
        result += "--- HOLDINGS ---\n"
        if not portfolio_holdings.empty:
            result += f"Total Holdings: {len(portfolio_holdings)}\n"
            result += f"Total Market Value: {portfolio_holdings['MV_Base'].sum():,.2f}\n"
            result += f"Securities: {portfolio_holdings['SecName'].unique().tolist()}\n"
            result += f"YTD P&L: {portfolio_holdings['PL_YTD'].sum():,.2f}\n\n"
        else:
            result += "No holdings found\n\n"
        
        # Trades Summary
        result += "--- TRADES ---\n"
        if not portfolio_trades.empty:
            result += f"Total Trades: {len(portfolio_trades)}\n"
            result += f"Buy Trades: {len(portfolio_trades[portfolio_trades['TradeTypeName'] == 'Buy'])}\n"
            result += f"Sell Trades: {len(portfolio_trades[portfolio_trades['TradeTypeName'] == 'Sell'])}\n"
            result += f"Total Principal: {portfolio_trades['Principal'].sum():,.2f}\n"
        else:
            result += "No trades found"
        
        return result
    except Exception as e:
        return f"Error: {str(e)}"


# ===================== FLEXIBLE FILTER TOOLS =====================

@tool
def get_holdings_columns() -> str:
    """
    Get all available column names in holdings.csv file.
    Use this to know which fields can be used for filtering.
    
    Returns:
        List of all column names in holdings data
    """
    try:
        df = pd.read_csv(HOLDINGS_FILE)
        columns = df.columns.tolist()
        return f"Available Holdings Columns:\n{columns}"
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def get_trades_columns() -> str:
    """
    Get all available column names in trades.csv file.
    Use this to know which fields can be used for filtering.
    
    Returns:
        List of all column names in trades data
    """
    try:
        df = pd.read_csv(TRADES_FILE)
        columns = df.columns.tolist()
        return f"Available Trades Columns:\n{columns}"
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def filter_holdings(column_name: str, value: str) -> str:
    """
    Filter holdings by any column and value. This is a flexible filter that works on any field.
    
    Args:
        column_name: The column to filter on (e.g., 'SecurityId', 'AsOfDate', 'CustodianName', 'DirectionName', 'ShortName', 'StrategyRefShortName', 'FXRate', 'Qty', etc.)
        value: The value to search for in that column
    
    Returns:
        Filtered holdings data
    
    Examples:
        filter_holdings("SecurityId", "273098") - Filter by security ID
        filter_holdings("CustodianName", "Well Prime") - Filter by custodian
        filter_holdings("DirectionName", "Long") - Filter by direction
        filter_holdings("AsOfDate", "01/08/23") - Filter by date
        filter_holdings("ShortName", "Garfield") - Filter by short name
    """
    try:
        df = pd.read_csv(HOLDINGS_FILE)
        
        if column_name not in df.columns:
            return f"Column '{column_name}' not found. Available columns: {df.columns.tolist()}"
        
        # Convert column to string for flexible matching
        df[column_name] = df[column_name].astype(str)
        filtered = df[df[column_name].str.contains(str(value), case=False, na=False)]
        
        if filtered.empty:
            return f"No holdings found where {column_name} contains '{value}'"
        
        return f"Found {len(filtered)} holdings where {column_name} contains '{value}':\n\n{filtered.to_string()}"
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def filter_holdings_exact(column_name: str, value: str) -> str:
    """
    Filter holdings by exact match on any column.
    
    Args:
        column_name: The column to filter on (e.g., 'SecurityId', 'Qty', 'Price')
        value: The exact value to match
    
    Returns:
        Filtered holdings data with exact match
    """
    try:
        df = pd.read_csv(HOLDINGS_FILE)
        
        if column_name not in df.columns:
            return f"Column '{column_name}' not found. Available columns: {df.columns.tolist()}"
        
        # Try numeric comparison first, then string
        try:
            numeric_value = float(value)
            filtered = df[df[column_name] == numeric_value]
        except ValueError:
            filtered = df[df[column_name].astype(str) == str(value)]
        
        if filtered.empty:
            return f"No holdings found where {column_name} = '{value}'"
        
        return f"Found {len(filtered)} holdings where {column_name} = '{value}':\n\n{filtered.to_string()}"
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def filter_holdings_multiple(filters: str) -> str:
    """
    Filter holdings by multiple conditions. Pass conditions as comma-separated key=value pairs.
    
    Args:
        filters: Comma-separated filters like "SecurityId=273098,DirectionName=Long,CustodianName=Well Prime"
    
    Returns:
        Holdings matching all filter conditions
    
    Examples:
        filter_holdings_multiple("SecurityId=273098,PortfolioName=Garfield")
        filter_holdings_multiple("SecurityTypeName=Bond,DirectionName=Long")
        filter_holdings_multiple("ShortName=Heather,SecurityTypeName=Equity")
    """
    try:
        df = pd.read_csv(HOLDINGS_FILE)
        
        # Parse filters
        filter_pairs = [f.strip() for f in filters.split(",")]
        
        for filter_pair in filter_pairs:
            if "=" not in filter_pair:
                continue
            col, val = filter_pair.split("=", 1)
            col = col.strip()
            val = val.strip()
            
            if col not in df.columns:
                return f"Column '{col}' not found. Available: {df.columns.tolist()}"
            
            df[col] = df[col].astype(str)
            df = df[df[col].str.contains(val, case=False, na=False)]
        
        if df.empty:
            return f"No holdings found matching filters: {filters}"
        
        return f"Found {len(df)} holdings matching filters:\n\n{df.to_string()}"
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def filter_trades(column_name: str, value: str) -> str:
    """
    Filter trades by any column and value. This is a flexible filter that works on any field.
    
    Args:
        column_name: The column to filter on (e.g., 'SecurityId', 'TradeTypeName', 'Ticker', 'CUSIP', 'ISIN', 'PortfolioName', 'CustodianName', 'Counterparty', etc.)
        value: The value to search for in that column
    
    Returns:
        Filtered trades data
    
    Examples:
        filter_trades("SecurityId", "276270") - Filter by security ID
        filter_trades("TradeTypeName", "Buy") - Filter by trade type
        filter_trades("Counterparty", "ABGS") - Filter by counterparty
        filter_trades("ISIN", "US0138171014") - Filter by ISIN
    """
    try:
        df = pd.read_csv(TRADES_FILE)
        
        if column_name not in df.columns:
            return f"Column '{column_name}' not found. Available columns: {df.columns.tolist()}"
        
        df[column_name] = df[column_name].astype(str)
        filtered = df[df[column_name].str.contains(str(value), case=False, na=False)]
        
        if filtered.empty:
            return f"No trades found where {column_name} contains '{value}'"
        
        return f"Found {len(filtered)} trades where {column_name} contains '{value}':\n\n{filtered.to_string()}"
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def filter_trades_exact(column_name: str, value: str) -> str:
    """
    Filter trades by exact match on any column.
    
    Args:
        column_name: The column to filter on (e.g., 'SecurityId', 'Quantity', 'Price', 'id')
        value: The exact value to match
    
    Returns:
        Filtered trades data with exact match
    """
    try:
        df = pd.read_csv(TRADES_FILE)
        
        if column_name not in df.columns:
            return f"Column '{column_name}' not found. Available columns: {df.columns.tolist()}"
        
        try:
            numeric_value = float(value)
            filtered = df[df[column_name] == numeric_value]
        except ValueError:
            filtered = df[df[column_name].astype(str) == str(value)]
        
        if filtered.empty:
            return f"No trades found where {column_name} = '{value}'"
        
        return f"Found {len(filtered)} trades where {column_name} = '{value}':\n\n{filtered.to_string()}"
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def filter_trades_multiple(filters: str) -> str:
    """
    Filter trades by multiple conditions. Pass conditions as comma-separated key=value pairs.
    
    Args:
        filters: Comma-separated filters like "SecurityId=276270,TradeTypeName=Buy"
    
    Returns:
        Trades matching all filter conditions
    
    Examples:
        filter_trades_multiple("SecurityId=276270,TradeTypeName=Buy")
        filter_trades_multiple("SecurityType=Equity,Counterparty=ABGS")
        filter_trades_multiple("PortfolioName=HoldCo 1,CustodianName=JP MORGAN")
    """
    try:
        df = pd.read_csv(TRADES_FILE)
        
        filter_pairs = [f.strip() for f in filters.split(",")]
        
        for filter_pair in filter_pairs:
            if "=" not in filter_pair:
                continue
            col, val = filter_pair.split("=", 1)
            col = col.strip()
            val = val.strip()
            
            if col not in df.columns:
                return f"Column '{col}' not found. Available: {df.columns.tolist()}"
            
            df[col] = df[col].astype(str)
            df = df[df[col].str.contains(val, case=False, na=False)]
        
        if df.empty:
            return f"No trades found matching filters: {filters}"
        
        return f"Found {len(df)} trades matching filters:\n\n{df.to_string()}"
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def search_everywhere(value: str) -> str:
    """
    Search for a value across ALL columns in both holdings and trades.
    Useful when you don't know which column contains the value.
    
    Args:
        value: The value to search for (e.g., '273098', 'Garfield', 'MSFT', 'Well Prime')
    
    Returns:
        All matching records from both holdings and trades
    """
    try:
        holdings_df = pd.read_csv(HOLDINGS_FILE)
        trades_df = pd.read_csv(TRADES_FILE)
        
        # Search in holdings
        holdings_mask = holdings_df.astype(str).apply(lambda x: x.str.contains(str(value), case=False, na=False)).any(axis=1)
        holdings_result = holdings_df[holdings_mask]
        
        # Search in trades
        trades_mask = trades_df.astype(str).apply(lambda x: x.str.contains(str(value), case=False, na=False)).any(axis=1)
        trades_result = trades_df[trades_mask]
        
        result = f"=== SEARCH RESULTS for '{value}' ===\n\n"
        
        result += f"--- HOLDINGS ({len(holdings_result)} found) ---\n"
        if not holdings_result.empty:
            result += holdings_result.to_string() + "\n\n"
        else:
            result += "No holdings found\n\n"
        
        result += f"--- TRADES ({len(trades_result)} found) ---\n"
        if not trades_result.empty:
            result += trades_result.to_string()
        else:
            result += "No trades found"
        
        return result
    except Exception as e:
        return f"Error: {str(e)}"


# List of all tools for easy import
all_data_tools = [
    # Holdings tools
    get_all_holdings,
    get_holdings_by_portfolio,
    get_holdings_by_security,
    get_holdings_by_security_type,
    get_holdings_summary,
    get_top_holdings_by_value,
    get_holdings_pnl,
    # Fund Performance tools
    get_fund_performance_ytd,
    get_fund_performance_mtd,
    get_fund_performance_qtd,
    get_top_performing_funds,
    get_worst_performing_funds,
    compare_fund_performance,
    # Trades tools
    get_all_trades,
    get_trades_by_type,
    get_trades_by_security,
    get_trades_by_portfolio,
    get_trades_by_security_type,
    get_trades_summary,
    get_top_trades_by_value,
    get_trades_by_counterparty,
    get_trades_by_custodian,
    # Combined tools
    search_by_ticker,
    get_portfolio_overview,
    # Flexible filter tools
    get_holdings_columns,
    get_trades_columns,
    filter_holdings,
    filter_holdings_exact,
    filter_holdings_multiple,
    filter_trades,
    filter_trades_exact,
    filter_trades_multiple,
    search_everywhere,
]
