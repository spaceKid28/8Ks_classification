import yfinance as yf
import os
from datetime import datetime, timedelta
import pandas as pd

def parse_folder_name(folder_name):
    """
    Parse folder name to extract ticker and date
    Format: Ticker_M_D_YYYY_Evening
    Example: MSFT_7_24_2025_Evening
    """
    parts = folder_name.split('_')
    ticker = parts[0]
    month = int(parts[1])
    day = int(parts[2])
    year = int(parts[3])
    
    filing_date = datetime(year, month, day)
    return ticker, filing_date

def get_price_change(ticker, filing_date):
    """
    Get the closing price before filing date and opening price after filing date
    """
    try:
        # Get a wider date range to ensure we have data
        start_date = filing_date - timedelta(days=10)
        end_date = filing_date + timedelta(days=10)
        
        # Download stock data
        stock = yf.Ticker(ticker)
        data = stock.history(start=start_date, end=end_date)
        
        if data.empty:
            print(f"No data found for {ticker}")
            return None, None, None
        
        # Convert filing_date to just date for comparison
        filing_date_only = filing_date.date()
        
        # Find most recent close BEFORE filing date
        before_data = data[data.index.date < filing_date_only]
        if before_data.empty:
            print(f"No data before {filing_date_only} for {ticker}")
            return None, None, None
        
        before_close = before_data['Close'].iloc[-1]
        before_date = before_data.index[-1].date()
        
        # Find most recent open AFTER filing date
        after_data = data[data.index.date > filing_date_only]
        if after_data.empty:
            print(f"No data after {filing_date_only} for {ticker}")
            return None, None, None
        
        after_open = after_data['Open'].iloc[0]
        after_date = after_data.index[0].date()
        
        # Calculate percentage change
        price_change = (after_open - before_close) / before_close * 100
        
        print(f"{ticker}: Closed at ${before_close:.2f} on {before_date}, "
              f"Opened at ${after_open:.2f} on {after_date}, "
              f"Change: {price_change:.2f}%")
        
        return before_close, after_open, price_change
    
    except Exception as e:
        print(f"Error processing {ticker}: {str(e)}")
        return None, None, None

def process_all_folders(data_folder):
    """
    Process all folders in the data directory
    """
    results = []
    
    for folder_name in os.listdir(data_folder):
        if os.path.isdir(os.path.join(data_folder, folder_name)):
            try:
                ticker, filing_date = parse_folder_name(folder_name)
                before_close, after_open, price_change = get_price_change(ticker, filing_date)
                
                results.append({
                    'folder': folder_name,
                    'ticker': ticker,
                    'filing_date': filing_date,
                    'before_close': before_close,
                    'after_open': after_open,
                    'price_change_pct': price_change
                })
                
            except Exception as e:
                print(f"Error processing folder {folder_name}: {str(e)}")
    
    return pd.DataFrame(results)

# Example usage:
if __name__ == "__main__":
    # Process single folder
    folder_name = "MSFT_7_24_2025_Evening"
    ticker, filing_date = parse_folder_name(folder_name)
    before_close, after_open, price_change = get_price_change(ticker, filing_date)
    
    # Or process all folders
    data_folder = "data"  # Path to your data folder
    if os.path.exists(data_folder):
        results_df = process_all_folders(data_folder)
        print("\nSummary of all results:")
        print(results_df)
        
        # Save results to CSV
        results_df.to_csv('stock_price_changes.csv', index=False)