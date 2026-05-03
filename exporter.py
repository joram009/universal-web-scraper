# the professional way to export data to csv
import pandas as pd
def export_data(data, filename, out_format):
    df = pd.DataFrame(data)
    if out_format == 'csv':
        df.to_csv(filename, index=False)
        print('Data exported to CSV format.')
    elif out_format == 'excel':
        df.to_excel(filename, index=False)
        print('Data exported to Excel format.')
    elif out_format == 'both':
        df.to_csv(filename + '.csv', index=False)
        df.to_excel(filename + '.xlsx', index=False)
        print('Data exported to both CSV and Excel formats.')
    else:
        raise ValueError('Unsupported format: {}'.format(out_format))
