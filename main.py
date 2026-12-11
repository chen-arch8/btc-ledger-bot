import json
import sys

# Limit the fallback position to six hours on the 15-minute feed.
FLOOR_MAX_STEPS = 24

states = {asset: {'closes': [], 'active': False, 'used': False,
                  'peak': 0, 'floor_step': None}
          for asset in ('ETH', 'SOL', 'RAY')}
start_time = None
issued = False

for line in sys.stdin:
    candle = json.loads(line)
    asset = candle['asset']
    timestamp = candle['t']
    if start_time is None:
        start_time = timestamp
    step = (timestamp - start_time) // 900000
    state = states[asset]
    closes = state['closes']
    close = int(candle['close'])
    opening = int(candle['open'])
    closes.append(close)
    action = '{"action":"hold"}'

    if state['active']:
        state['peak'] = max(state['peak'], close)
        floor_step = state['floor_step']
        if floor_step is not None:
            exit_signal = close < opening or step - floor_step >= FLOOR_MAX_STEPS
        else:
            exit_signal = (len(closes) >= 32 and
                           sum(closes[-8:]) * 32 < sum(closes[-32:]) * 8)
            exit_signal = exit_signal or close * 1000 <= state['peak'] * 985
        if exit_signal:
            action = '{"action":"sell","pct":100}'
            state['active'] = False
    elif not state['used']:
        cross = False
        if len(closes) >= 33:
            prev_fast = sum(closes[-9:-1])
            prev_slow = sum(closes[-33:-1])
            fast = sum(closes[-8:])
            slow = sum(closes[-32:])
            cross = prev_fast * 32 <= prev_slow * 8 and fast * 32 > slow * 8
        floor = not issued and asset == 'ETH' and step >= 200
        if floor or (step >= 48 and cross and close * 10000 >= opening * 10015):
            action = '{"action":"buy","pct":20}'
            state['active'] = True
            state['used'] = True
            state['peak'] = close
            state['floor_step'] = step if floor else None
            issued = True
    print(action, flush=True)
