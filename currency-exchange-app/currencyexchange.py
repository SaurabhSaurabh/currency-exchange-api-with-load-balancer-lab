from flask import Flask, request, jsonify

app = Flask(__name__)

# Simple exchange rate table (base: USD)
exchange_rates = {
    'USD': 1.0,
    'INR': 83.25,
    'EUR': 0.93,
    'GBP': 0.81,
    'JPY': 151.2
}

@app.route('/convert', methods=['POST'])
def convert():
    data = request.get_json()
    amount = data.get('amount')
    from_currency = data.get('from_currency')
    to_currency = data.get('to_currency')

    if not all([amount, from_currency, to_currency]):
        return jsonify({'error': 'Missing required fields'}), 400

    if from_currency not in exchange_rates or to_currency not in exchange_rates:
        return jsonify({'error': 'Unsupported currency'}), 400

    try:
        # Convert to USD first, then to target currency
        amount_in_usd = float(amount) / exchange_rates[from_currency]
        converted_amount = amount_in_usd * exchange_rates[to_currency]

        return jsonify({
            'converted_amount': round(converted_amount, 2),
            'rate': round(exchange_rates[to_currency] / exchange_rates[from_currency], 4),
            'from': from_currency,
            'to': to_currency
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
