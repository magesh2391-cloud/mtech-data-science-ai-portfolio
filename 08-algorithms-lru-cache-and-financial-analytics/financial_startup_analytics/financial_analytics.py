"""
Financial Analytics - Stock Price Analysis
Assignment 1 - PS05

This program analyzes daily stock prices to calculate moving averages
and detect growth patterns using arrays/lists.
"""

def read_input(filename):
    """Read and parse stock price data from input file"""
    with open(filename, 'r') as f:
        num_companies = int(f.readline().strip())
        num_days = int(f.readline().strip())
        
        stock_data = []
        for i in range(num_companies):
            prices = list(map(int, f.readline().strip().split()))
            stock_data.append(prices)
    
    return num_companies, num_days, stock_data


def calculate_moving_average(prices, window_size=7):
    """
    Calculate moving averages using a sliding window approach.
    For each window, sum the prices and divide by window size.
    
    Time complexity: O(n*w)
    Space complexity: O(n)
    """
    moving_averages = []
    num_averages = len(prices) - window_size + 1
    
    for i in range(num_averages):
        # Sum the current window
        window_sum = 0
        for j in range(window_size):
            window_sum += prices[i + j]
        
        average = window_sum / window_size
        moving_averages.append(round(average, 2))
    
    return moving_averages


def detect_growth_patterns(prices, consecutive_count=3):
    """
    Find all instances where prices increase consecutively.
    Returns list of (start_day, end_day) tuples for each pattern.
    
    Time complexity: O(n)
    """
    patterns = []
    
    if len(prices) < consecutive_count + 1:
        return patterns
    
    # Check each possible window
    for i in range(len(prices) - consecutive_count):
        # Verify all transitions in this window are increases
        is_growth_pattern = True
        for j in range(consecutive_count):
            if prices[i + j + 1] <= prices[i + j]:
                is_growth_pattern = False
                break
        
        if is_growth_pattern:
            # Store as 1-indexed days
            patterns.append((i + 1, i + consecutive_count + 1))
    
    return patterns


def format_growth_patterns(patterns):
    """Convert pattern tuples to formatted strings like 'Days (1,2,3)'"""
    formatted = []
    
    for start, end in patterns:
        days = list(range(start, end + 1))
        days_str = "Days ({0})".format(','.join(map(str, days)))
        formatted.append(days_str)
    
    return formatted


def write_output(filename, num_companies, stock_data, moving_averages_list, growth_patterns_list):
    """Write moving averages and growth patterns to output file"""
    with open(filename, 'w') as f:
        # Part 1: Moving Averages
        f.write("(1) Output: 7-Day Moving Average\n\n")
        f.write("Formula used:\n")
        f.write("MA = Sum of 7 consecutive days / 7\n\n")
        
        for i in range(num_companies):
            f.write("Company {0} Moving Averages:\n\n".format(i+1))
            moving_averages = moving_averages_list[i]
            
            f.write("{0:<15} {1:<40} {2}\n".format('Window (Days)', 'Prices', 'Average'))
            
            window_size = 7
            for j in range(len(moving_averages)):
                window_prices = stock_data[i][j:j+window_size]
                prices_str = ' '.join(map(str, window_prices))
                day_range = "Day {0}-{1}".format(j+1, j+window_size)
                
                f.write("{0:<15} {1:<40} {2}\n".format(day_range, prices_str, moving_averages[j]))
            
            f.write("\n")
        
        # Part 2: Growth Patterns
        f.write("(2) Output: Growth Pattern Detection (3 Consecutive Increases)\n\n")
        
        for i in range(num_companies):
            f.write("Company {0} Growth Patterns:\n\n".format(i+1))
            patterns = growth_patterns_list[i]
            formatted_patterns = format_growth_patterns(patterns)
            
            if formatted_patterns:
                for pattern in formatted_patterns:
                    f.write("{0}\n".format(pattern))
            else:
                f.write("No growth patterns detected.\n")
            
            f.write("\n")


def main():
    """Main execution function"""
    input_file = "inputPS06.txt"
    output_file = "outputPS06.txt"
    
    try:
        print("Reading input data...")
        num_companies, num_days, stock_data = read_input(input_file)
        
        print("Number of Companies: {0}".format(num_companies))
        print("Number of Days: {0}".format(num_days))
        print()
        
        print("Calculating 7-day moving averages...")
        moving_averages_list = []
        
        for i in range(num_companies):
            moving_avg = calculate_moving_average(stock_data[i], window_size=7)
            moving_averages_list.append(moving_avg)
            print("Company {0}: {1} moving averages calculated".format(i+1, len(moving_avg)))
        
        print()
        
        print("Detecting growth patterns (3 consecutive increases)...")
        growth_patterns_list = []
        
        for i in range(num_companies):
            patterns = detect_growth_patterns(stock_data[i], consecutive_count=3)
            growth_patterns_list.append(patterns)
            print("Company {0}: {1} growth patterns detected".format(i+1, len(patterns)))
        
        print()
        
        print("Writing output to file...")
        write_output(output_file, num_companies, stock_data, 
                    moving_averages_list, growth_patterns_list)
        
        print("\nOutput successfully written to '{0}'".format(output_file))
        print("\nProgram completed successfully!")
        
    except FileNotFoundError:
        print("Error: Input file '{0}' not found!".format(input_file))
        print("Please ensure the input file exists in the same directory.")
    except Exception as e:
        print("An error occurred: {0}".format(str(e)))


if __name__ == "__main__":
    main()