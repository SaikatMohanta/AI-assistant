import pandas as pd
from datetime import datetime
import json

class PatternLearner:
    def __init__(self):
        self.user_actions = []
        self.patterns = {}
        
    def record_action(self, action, context):
        timestamp = datetime.now()
        self.user_actions.append({
            'action': action,
            'context': context,
            'timestamp': timestamp,
            'hour': timestamp.hour,
            'day': timestamp.weekday()
        })
    
    def analyze_patterns(self):
        df = pd.DataFrame(self.user_actions)
        if len(df) < 10:  # Need minimum data points
            return
            
        # Analyze temporal patterns
        hourly_patterns = df.groupby('hour')['action'].agg(['count', 'unique'])
        daily_patterns = df.groupby('day')['action'].agg(['count', 'unique'])
        
        self.patterns = {
            'hourly': hourly_patterns.to_dict(),
            'daily': daily_patterns.to_dict()
        }
    
    def get_suggestions(self, current_time):
        if not self.patterns:
            return None
            
        hour = current_time.hour
        day = current_time.weekday()
        
        # Return relevant suggestions based on patterns
        return self.patterns.get('hourly', {}).get(hour, [])