#!/usr/bin/env python3
# Test script for HiveNavigator write support

import os
import tempfile
import shutil
from hivenavigator import HiveNavigator, REG_SZ, REG_DWORD, REG_BINARY, REG_MULTI_SZ


def test_hivenavigator_write():
    """Test the write support of HiveNavigator class"""
    # Create a temporary directory for testing
    test_dir = tempfile.mkdtemp()
    try:
        # Path to a test BCD file (using one of the existing test files)
        original_bcd = os.path.join(os.path.dirname(__file__), 'test', 'BCDfresh')
        
        # Create a copy to work with
        test_bcd = os.path.join(test_dir, 'BCDtest')
        shutil.copy2(original_bcd, test_bcd)
        
        print(f"Testing HiveNavigator write support using {test_bcd}")
        
        # Test 1: Open the hive and navigate
        print("\nTest 1: Open hive and basic navigation")
        nav = HiveNavigator(test_bcd)
        print(f"Root path: {nav.tell()}")
        
        # Test 2: Create a new key
        print("\nTest 2: Create a new key")
        new_key = nav.create_key('TestKey')
        print(f"Created new key: {new_key.tell()}")
        assert nav.exists('TestKey'), "Failed to create new key"
        
        # Test 3: Set values of different types
        print("\nTest 3: Set values of different types")
        new_key.set_value('StringValue', 'Hello World')  # Auto-detect as REG_SZ
        new_key.set_value('DwordValue', 12345, REG_DWORD)
        new_key.set_value('BinaryValue', b'\x01\x02\x03\x04')
        new_key.set_value('MultiStringValue', ['Line 1', 'Line 2', 'Line 3'], REG_MULTI_SZ)
        
        # Verify the values were set correctly
        assert new_key.value('StringValue') == 'Hello World'
        assert new_key.value('DwordValue') == 12345
        assert new_key.value('BinaryValue') == b'\x01\x02\x03\x04'
        assert new_key.value('MultiStringValue') == ['Line 1', 'Line 2', 'Line 3']
        print("All values were set correctly")
        
        # Test 4: Create nested keys
        print("\nTest 4: Create nested keys")
        nested_key = nav.create_key('TestKey/NestedKey/DeepKey')
        print(f"Created nested key: {nested_key.tell()}")
        assert nav.exists('TestKey/NestedKey/DeepKey'), "Failed to create nested key"
        
        # Set a value in the nested key
        nested_key.set_value('NestedValue', 'This is a nested value')
        assert nested_key.value('NestedValue') == 'This is a nested value'
        
        # Test 5: Delete a value
        print("\nTest 5: Delete a value")
        new_key.delete_value('StringValue')
        try:
            new_key.value('StringValue')
            assert False, "Failed to delete value"
        except KeyError:
            print("Value was successfully deleted")
        
        # Test 6: Delete a key
        print("\nTest 6: Delete a key")
        nav.delete_key('TestKey/NestedKey')
        try:
            nav.get('TestKey/NestedKey')
            assert False, "Failed to delete key"
        except ValueError:
            print("Key was successfully deleted")
        
        # Test 7: Save changes
        print("\nTest 7: Save changes")
        nav.save()
        print("Changes were saved")
        
        # Test 8: Export a key
        print("\nTest 8: Export a key")
        export_file = os.path.join(test_dir, 'exported.reg')
        nav.export('TestKey', export_file)
        assert os.path.exists(export_file), "Failed to export key"
        print(f"Key was exported to {export_file}")
        
        # Test 9: Reopen the hive and verify changes persist
        print("\nTest 9: Reopen the hive and verify changes persist")
        new_nav = HiveNavigator(test_bcd)
        assert new_nav.exists('TestKey'), "Key was not saved properly"
        reopened_key = new_nav.get('TestKey')
        assert reopened_key.value('DwordValue') == 12345, "Value was not saved properly"
        print("All changes persisted after reopening")
        
        print("\nAll tests passed successfully!")
        return True
        
    except Exception as e:
        print(f"\nTest failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        # Clean up the temporary directory
        shutil.rmtree(test_dir)


if __name__ == '__main__':
    test_hivenavigator_write()