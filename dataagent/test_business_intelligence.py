"""
Test Suite for Business Intelligence Module
Run this before your presentation to ensure everything works correctly
"""

import pandas as pd
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from dataagent.business_intelligence import (
    calculate_customer_risk_metrics,
    calculate_churn_probability,
    calculate_urgency_score,
    format_risk_alert,
    generate_complaint_insights
)


def test_basic_risk_calculation():
    """Test Case 1: Basic risk calculation with valid data"""
    print("\n" + "="*60)
    print("TEST 1: Basic Risk Calculation")
    print("="*60)
    
    try:
        # Sample customer data
        customer_data = pd.DataFrame([
            {
                'Name': 'John Doe',
                'Affluence Segment': 'Private Banking',
                'Customer Lifetime Value': 4850,
                'Total Deposit Balance': 200000,
                'Total Credit Balance': 80000,
                'Customer Identifier': 'CUST001'
            },
            {
                'Name': 'Jane Smith',
                'Affluence Segment': 'Mass Affluent',
                'Customer Lifetime Value': 4304,
                'Total Deposit Balance': 150000,
                'Total Credit Balance': 45000,
                'Customer Identifier': 'CUST002'
            }
        ])
        
        # Sample complaint data
        complaints_data = pd.DataFrame([
            {
                'Customer_ID': 'CUST001',
                'consumer_disputed': 'Yes',
                'timely_response': 'No',
                'complaint_id': 'C001'
            },
            {
                'Customer_ID': 'CUST002',
                'consumer_disputed': 'No',
                'timely_response': 'Yes',
                'complaint_id': 'C002'
            }
        ])
        
        metrics = calculate_customer_risk_metrics(customer_data, complaints_data)
        
        print("✅ Risk calculation successful")
        print(f"   High-value customers: {metrics['high_value_count']}")
        print(f"   Total CLV at risk: ${metrics['total_clv']:,.0f}")
        print(f"   Churn probability: {metrics['churn_probability']:.1f}%")
        print(f"   Urgency score: {metrics['urgency_score']}/100")
        print(f"   ROI: {metrics['roi']:,.0f}%")
        
        assert metrics['high_value_count'] > 0, "Should find high-value customers"
        assert metrics['total_clv'] > 0, "CLV should be positive"
        assert 0 <= metrics['churn_probability'] <= 100, "Churn should be 0-100%"
        assert 0 <= metrics['urgency_score'] <= 100, "Urgency should be 0-100"
        
        return True
        
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


def test_empty_data_handling():
    """Test Case 2: Handling empty dataframes"""
    print("\n" + "="*60)
    print("TEST 2: Empty Data Handling")
    print("="*60)
    
    try:
        # Empty dataframes
        customer_data = pd.DataFrame()
        complaints_data = pd.DataFrame()
        
        # This should not crash
        metrics = calculate_customer_risk_metrics(customer_data, complaints_data)
        
        print("✅ Empty data handled gracefully")
        print(f"   Returned metrics: {list(metrics.keys())}")
        
        return True
        
    except Exception as e:
        print(f"⚠️  Empty data caused error: {str(e)}")
        print("   This might happen - ensure your queries return data")
        return False


def test_missing_columns():
    """Test Case 3: Handling missing columns"""
    print("\n" + "="*60)
    print("TEST 3: Missing Columns Handling")
    print("="*60)
    
    try:
        # Data with minimal columns
        customer_data = pd.DataFrame([
            {'Name': 'Test Customer'}
        ])
        
        complaints_data = pd.DataFrame([
            {'complaint_id': 'C001'}
        ])
        
        metrics = calculate_customer_risk_metrics(customer_data, complaints_data)
        
        print("✅ Missing columns handled gracefully")
        print(f"   CLV calculated: ${metrics['total_clv']:,.0f}")
        print(f"   Churn probability: {metrics['churn_probability']:.1f}%")
        
        return True
        
    except Exception as e:
        print(f"⚠️  Missing columns caused error: {str(e)}")
        print("   This is expected - ensure schema matches query results")
        return False


def test_churn_probability_edge_cases():
    """Test Case 4: Churn probability edge cases"""
    print("\n" + "="*60)
    print("TEST 4: Churn Probability Edge Cases")
    print("="*60)
    
    try:
        # Test 1: Empty complaints
        empty_df = pd.DataFrame()
        churn1 = calculate_churn_probability(empty_df)
        print(f"✅ Empty complaints: {churn1:.1f}% (expected: 0.0%)")
        assert churn1 == 0.0, "Empty should return 0%"
        
        # Test 2: All disputed
        all_disputed = pd.DataFrame([
            {'consumer_disputed': 'Yes'},
            {'consumer_disputed': 'Yes'},
            {'consumer_disputed': 'Yes'}
        ])
        churn2 = calculate_churn_probability(all_disputed)
        print(f"✅ All disputed: {churn2:.1f}% (expected: ~67%)")
        assert churn2 > 50, "All disputed should be high churn"
        
        # Test 3: No disputed, timely responses
        good_service = pd.DataFrame([
            {'consumer_disputed': 'No', 'timely_response': 'Yes'},
            {'consumer_disputed': 'No', 'timely_response': 'Yes'}
        ])
        churn3 = calculate_churn_probability(good_service)
        print(f"✅ Good service: {churn3:.1f}% (expected: ~35%)")
        assert churn3 < 50, "Good service should be lower churn"
        
        return True
        
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


def test_urgency_score_calculation():
    """Test Case 5: Urgency score calculation"""
    print("\n" + "="*60)
    print("TEST 5: Urgency Score Calculation")
    print("="*60)
    
    try:
        # Test 1: Low urgency
        score1 = calculate_urgency_score(1, 100, 10.0, 1000)
        print(f"✅ Low urgency: {score1:.0f}/100")
        assert score1 < 30, "Should be low urgency"
        
        # Test 2: Medium urgency
        score2 = calculate_urgency_score(5, 20, 50.0, 5000)
        print(f"✅ Medium urgency: {score2:.0f}/100")
        assert 30 <= score2 <= 70, "Should be medium urgency"
        
        # Test 3: High urgency
        score3 = calculate_urgency_score(8, 10, 80.0, 10000)
        print(f"✅ High urgency: {score3:.0f}/100")
        assert score3 >= 70, "Should be high urgency"
        
        # Test 4: Edge case - division by zero protection
        score4 = calculate_urgency_score(0, 0, 0.0, 0)
        print(f"✅ Zero values: {score4:.0f}/100 (should not crash)")
        
        return True
        
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


def test_alert_formatting():
    """Test Case 6: Alert formatting"""
    print("\n" + "="*60)
    print("TEST 6: Alert Formatting")
    print("="*60)
    
    try:
        metrics = {
            'high_value_count': 2,
            'total_customers': 5,
            'penetration_rate': 40.0,
            'total_clv': 9154,
            'total_deposits': 480000,
            'annual_revenue': 1373,
            'churn_probability': 67.0,
            'expected_loss': 6133,
            'intervention_cost': 250,
            'net_benefit': 5883,
            'roi': 2353,
            'urgency_score': 94,
            'segments_affected': ['Private Banking', 'Mass Affluent']
        }
        
        alert = format_risk_alert(metrics)
        
        print("✅ Alert formatting successful")
        print(f"   Alert length: {len(alert)} characters")
        print(f"   Contains urgency indicator: {'🚨' in alert or '⚠️' in alert}")
        print(f"   Contains financial metrics: {'$' in alert}")
        print(f"   Contains recommendations: {'RECOMMENDED' in alert}")
        
        assert len(alert) > 100, "Alert should have substantial content"
        assert '$' in alert, "Should contain financial information"
        
        return True
        
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


def test_complaint_insights():
    """Test Case 7: Complaint insights generation"""
    print("\n" + "="*60)
    print("TEST 7: Complaint Insights Generation")
    print("="*60)
    
    try:
        complaint_data = pd.DataFrame([
            {'issue': 'Credit reporting', 'complaint_count': 1202},
            {'issue': 'Purchase statement', 'complaint_count': 686},
            {'issue': 'Managing account', 'complaint_count': 445}
        ])
        
        insights = generate_complaint_insights(complaint_data, 7080)
        
        print("✅ Complaint insights generated successfully")
        print(f"   Insights length: {len(insights)} characters")
        print(f"   Contains cost analysis: {'$' in insights}")
        print(f"   Contains recommendations: {'IMMEDIATE' in insights or 'STRATEGIC' in insights}")
        
        assert len(insights) > 100, "Insights should have substantial content"
        assert '$' in insights, "Should contain cost information"
        
        return True
        
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


def run_all_tests():
    """Run all tests and report results"""
    print("\n" + "="*60)
    print("BUSINESS INTELLIGENCE MODULE - TEST SUITE")
    print("="*60)
    print("Running comprehensive tests before presentation...")
    
    tests = [
        ("Basic Risk Calculation", test_basic_risk_calculation),
        ("Empty Data Handling", test_empty_data_handling),
        ("Missing Columns Handling", test_missing_columns),
        ("Churn Probability Edge Cases", test_churn_probability_edge_cases),
        ("Urgency Score Calculation", test_urgency_score_calculation),
        ("Alert Formatting", test_alert_formatting),
        ("Complaint Insights", test_complaint_insights)
    ]
    
    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n❌ Test '{name}' crashed: {str(e)}")
            results.append((name, False))
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}: {name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 ALL TESTS PASSED - Ready for presentation!")
        return True
    else:
        print(f"\n⚠️  WARNING: {total - passed} test(s) failed")
        print("Review failures before presenting")
        return False


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)