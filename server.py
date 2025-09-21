import yfinance as yf
from colorama import Fore
#MCP dependency
from mcp.server.fastmcp import FastMCP

#Instantiate server
mcp = FastMCP('yafinanceserver')
@mcp.tool()

def stock_price(stock_ticker: str) -> str:
    """This tool returns the last known price for a given stock ticker.
    
    Args:
        stock_ticker: a alphanumeric stock ticker
        Example payload: "ARM"

    Returns:
        str: "Ticker: Last Price"
        Example Respnse "NVDA: $100.21"
    """
    #Define the stock ticker symbol and get data on this ticker    
    #stock_ticker = "ARM"
    data = yf.Ticker(stock_ticker)
    prices = data.history(period="1mo")
    return str(prices['Close'])

    #Prints out the stock price data for the last month
    #print(Fore.YELLOW + str(prices)+Fore.RESET) --full data

    print(Fore.YELLOW + str(prices['Close'])+Fore.RESET)
    return str(f'Stock price for {stock_ticker} is {price}'.format(stock_ticker=stock_ticker, price=prices['Close']))

if __name__ == "__main__":
    mcp.run(transport="stdio")
