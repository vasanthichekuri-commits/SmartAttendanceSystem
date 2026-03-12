#!/usr/bin/env python3
"""
Test script to verify the Present List functionality
Run this to see what the present list should display
"""

import requests
from datetime import datetime
import json

def test_present_list():
    print("\n" + "="*70)
    print("SMART ATTENDANCE SYSTEM - PRESENT LIST DEBUG TEST")
    print("="*70 + "\n")
    
    API_URL = "http://localhost:5000/api"
    
    # Test 1: Check API availability
    print("TEST 1: API Connectivity")
    print("-" * 70)
    try:
        response = requests.get(f"{API_URL}/attendance", timeout=5)
        print(f"✓ API Endpoint: {API_URL}/attendance")
        print(f"✓ Status Code: {response.status_code}")
        print(f"✓ Response Type: {type(response.json())}")
    except Exception as e:
        print(f"✗ Error connecting to API: {e}")
        return
    
    # Test 2: Get attendance data
    print("\n\nTEST 2: Attendance Data")
    print("-" * 70)
    try:
        data = response.json()
        print(f"✓ Total Records: {len(data)}")
        print(f"✓ Data Sample:")
        if data:
            print(f"  First record: {json.dumps(data[0], indent=2)}")
            print(f"  Last record: {json.dumps(data[-1], indent=2)}")
    except Exception as e:
        print(f"✗ Error parsing data: {e}")
        return
    
    # Test 3: Filter for today
    print("\n\nTEST 3: Filter for Today")
    print("-" * 70)
    today = datetime.now().strftime("%Y-%m-%d")
    print(f"✓ Today's Date: {today}")
    
    present_today = [r for r in data if r.get("date") == today]
    print(f"✓ Records for Today: {len(present_today)}")
    
    if present_today:
        print(f"✓ Status: DATA AVAILABLE FOR PRESENT LIST")
    else:
        print(f"✗ Status: NO DATA (Present list would show 'No attendance marked for today')")
        return
    
    # Test 4: Render present list
    print("\n\nTEST 4: Present List Rendering")
    print("-" * 70)
    print("The present list would display:\n")
    
    reversed_data = list(reversed(present_today))
    for i, record in enumerate(reversed_data, 1):
        name = record.get("name", "Unknown")
        date = record.get("date", "Unknown")
        time = record.get("time", "Unknown")
        record_id = record.get("id", "?")
        
        print(f"{i:2d}. ✅ {name:20s} | {date} at {time} | ID: {record_id}")
    
    print(f"\n✓ Total items to display: {len(present_today)}")
    
    # Test 5: JavaScript Logic Test
    print("\n\nTEST 5: JavaScript Logic Verification")
    print("-" * 70)
    
    issues = []
    
    # Check if records have IDs
    missing_ids = [r for r in present_today if "id" not in r or r["id"] is None]
    if missing_ids:
        issues.append(f"⚠ {len(missing_ids)} records missing IDs")
    else:
        print("✓ All records have IDs")
    
    # Check date format
    invalid_dates = [r for r in present_today if r.get("date") != today]
    if invalid_dates:
        issues.append(f"⚠ {len(invalid_dates)} records have unexpected dates")
    else:
        print("✓ All records have correct date format")
    
    # Check for required fields
    required_fields = ["name", "date", "time", "id"]
    for field in required_fields:
        missing = [r for r in present_today if field not in r]
        if missing:
            issues.append(f"⚠ {len(missing)} records missing '{field}' field")
        else:
            print(f"✓ All records have '{field}' field")
    
    if issues:
        print("\nWARNINGS:")
        for issue in issues:
            print(f"  {issue}")
    
    # Final Status
    print("\n\nFINAL STATUS")
    print("-" * 70)
    if len(present_today) > 0 and not issues:
        print("✓ PRESENT LIST SHOULD DISPLAY CORRECTLY")
        print(f"✓ Ready to show {len(present_today)} attendance records")
    elif len(present_today) > 0:
        print("⚠ PRESENT LIST MAY HAVE DISPLAY ISSUES")
        print(f"  - {len(issues)} issues detected")
    else:
        print("✗ PRESENT LIST WOULD BE EMPTY")
        print("  - No attendance data for today")
    
    print("\n" + "="*70)
    print("HOW TO FIX IF NOT SHOWING:")
    print("="*70)
    print("1. Make sure you CLICKED the '✅ Present List' button in the app")
    print("2. Check browser console (F12) for JavaScript errors")
    print("3. Check that all servers are running (Node.js on 5000, Python on 5001)")
    print("4. Try hard refresh (Ctrl+F5) to clear browser cache")
    print("\n")

if __name__ == "__main__":
    test_present_list()
