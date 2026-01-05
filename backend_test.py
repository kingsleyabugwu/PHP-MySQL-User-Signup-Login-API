#!/usr/bin/env python3
"""
ReadIT Backend API Testing Suite
Tests all backend endpoints for the ReadIT eBook platform
"""

import requests
import json
import sys
from typing import Dict, Any, List

# Backend API URL from frontend/.env
BASE_URL = "https://readit-ebooks.preview.emergentagent.com/api"

class ReadITAPITester:
    def __init__(self):
        self.base_url = BASE_URL
        self.session = requests.Session()
        self.test_results = []
        
    def log_test(self, test_name: str, success: bool, details: str = ""):
        """Log test results"""
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status} {test_name}")
        if details:
            print(f"   Details: {details}")
        
        self.test_results.append({
            "test": test_name,
            "success": success,
            "details": details
        })
    
    def test_root_endpoint(self):
        """Test the root API endpoint"""
        try:
            response = self.session.get(f"{self.base_url}/")
            if response.status_code == 200:
                data = response.json()
                if "ReadIT API" in data.get("message", ""):
                    self.log_test("Root endpoint", True, f"Message: {data['message']}")
                else:
                    self.log_test("Root endpoint", False, f"Unexpected message: {data}")
            else:
                self.log_test("Root endpoint", False, f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Root endpoint", False, f"Exception: {str(e)}")
    
    def test_get_all_ebooks(self):
        """Test GET /api/ebooks without filters"""
        try:
            response = self.session.get(f"{self.base_url}/ebooks")
            if response.status_code == 200:
                data = response.json()
                if "ebooks" in data and "count" in data:
                    ebooks = data["ebooks"]
                    count = data["count"]
                    if count > 0 and len(ebooks) == count:
                        # Verify ebook structure
                        first_ebook = ebooks[0]
                        required_fields = ["id", "title", "author", "price", "category", "description", "cover", "rating"]
                        missing_fields = [field for field in required_fields if field not in first_ebook]
                        
                        if not missing_fields:
                            self.log_test("Get all ebooks", True, f"Retrieved {count} ebooks with complete structure")
                        else:
                            self.log_test("Get all ebooks", False, f"Missing fields: {missing_fields}")
                    else:
                        self.log_test("Get all ebooks", False, f"Count mismatch: expected {count}, got {len(ebooks)}")
                else:
                    self.log_test("Get all ebooks", False, f"Missing 'ebooks' or 'count' in response: {data}")
            else:
                self.log_test("Get all ebooks", False, f"Status: {response.status_code}, Response: {response.text}")
        except Exception as e:
            self.log_test("Get all ebooks", False, f"Exception: {str(e)}")
    
    def test_search_ebooks_by_title(self):
        """Test GET /api/ebooks with title search"""
        try:
            # Search for "Rich" (should match "Rich Dad Poor Dad")
            response = self.session.get(f"{self.base_url}/ebooks?search=Rich")
            if response.status_code == 200:
                data = response.json()
                ebooks = data.get("ebooks", [])
                if len(ebooks) > 0:
                    # Check if any ebook title contains "Rich"
                    found_match = any("Rich" in ebook.get("title", "").lower() or "rich" in ebook.get("title", "") for ebook in ebooks)
                    if found_match:
                        self.log_test("Search ebooks by title", True, f"Found {len(ebooks)} ebooks matching 'Rich'")
                    else:
                        self.log_test("Search ebooks by title", False, f"No ebooks with 'Rich' in title found")
                else:
                    self.log_test("Search ebooks by title", False, "No ebooks returned for search 'Rich'")
            else:
                self.log_test("Search ebooks by title", False, f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Search ebooks by title", False, f"Exception: {str(e)}")
    
    def test_search_ebooks_by_author(self):
        """Test GET /api/ebooks with author search"""
        try:
            # Search for "Robert" (should match "Robert Kiyosaki")
            response = self.session.get(f"{self.base_url}/ebooks?search=Robert")
            if response.status_code == 200:
                data = response.json()
                ebooks = data.get("ebooks", [])
                if len(ebooks) > 0:
                    # Check if any ebook author contains "Robert"
                    found_match = any("Robert" in ebook.get("author", "").lower() or "robert" in ebook.get("author", "") for ebook in ebooks)
                    if found_match:
                        self.log_test("Search ebooks by author", True, f"Found {len(ebooks)} ebooks by authors matching 'Robert'")
                    else:
                        self.log_test("Search ebooks by author", False, f"No ebooks by authors with 'Robert' found")
                else:
                    self.log_test("Search ebooks by author", False, "No ebooks returned for author search 'Robert'")
            else:
                self.log_test("Search ebooks by author", False, f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Search ebooks by author", False, f"Exception: {str(e)}")
    
    def test_filter_ebooks_by_category(self):
        """Test GET /api/ebooks with category filter"""
        try:
            # Filter by "Finance" category
            response = self.session.get(f"{self.base_url}/ebooks?category=Finance")
            if response.status_code == 200:
                data = response.json()
                ebooks = data.get("ebooks", [])
                if len(ebooks) > 0:
                    # Check if all ebooks are in Finance category
                    all_finance = all(ebook.get("category") == "Finance" for ebook in ebooks)
                    if all_finance:
                        self.log_test("Filter ebooks by category", True, f"Found {len(ebooks)} Finance ebooks")
                    else:
                        categories = [ebook.get("category") for ebook in ebooks]
                        self.log_test("Filter ebooks by category", False, f"Mixed categories: {categories}")
                else:
                    self.log_test("Filter ebooks by category", False, "No Finance ebooks found")
            else:
                self.log_test("Filter ebooks by category", False, f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Filter ebooks by category", False, f"Exception: {str(e)}")
    
    def test_get_single_ebook(self):
        """Test GET /api/ebooks/{id}"""
        try:
            # First get all ebooks to get a valid ID
            response = self.session.get(f"{self.base_url}/ebooks")
            if response.status_code == 200:
                data = response.json()
                ebooks = data.get("ebooks", [])
                if len(ebooks) > 0:
                    ebook_id = ebooks[0]["id"]
                    
                    # Now test getting single ebook
                    single_response = self.session.get(f"{self.base_url}/ebooks/{ebook_id}")
                    if single_response.status_code == 200:
                        single_ebook = single_response.json()
                        if single_ebook.get("id") == ebook_id:
                            self.log_test("Get single ebook", True, f"Retrieved ebook: {single_ebook.get('title')}")
                        else:
                            self.log_test("Get single ebook", False, f"ID mismatch: expected {ebook_id}, got {single_ebook.get('id')}")
                    else:
                        self.log_test("Get single ebook", False, f"Status: {single_response.status_code}")
                else:
                    self.log_test("Get single ebook", False, "No ebooks available to test single ebook endpoint")
            else:
                self.log_test("Get single ebook", False, f"Failed to get ebooks list: {response.status_code}")
        except Exception as e:
            self.log_test("Get single ebook", False, f"Exception: {str(e)}")
    
    def test_get_single_ebook_invalid_id(self):
        """Test GET /api/ebooks/{id} with invalid ID"""
        try:
            invalid_id = "invalid-ebook-id-12345"
            response = self.session.get(f"{self.base_url}/ebooks/{invalid_id}")
            if response.status_code == 404:
                self.log_test("Get single ebook (invalid ID)", True, "Correctly returned 404 for invalid ID")
            else:
                self.log_test("Get single ebook (invalid ID)", False, f"Expected 404, got {response.status_code}")
        except Exception as e:
            self.log_test("Get single ebook (invalid ID)", False, f"Exception: {str(e)}")
    
    def test_get_testimonials(self):
        """Test GET /api/testimonials"""
        try:
            response = self.session.get(f"{self.base_url}/testimonials")
            if response.status_code == 200:
                data = response.json()
                if "testimonials" in data:
                    testimonials = data["testimonials"]
                    if len(testimonials) > 0:
                        # Verify testimonial structure
                        first_testimonial = testimonials[0]
                        required_fields = ["id", "name", "role", "content", "rating", "avatar"]
                        missing_fields = [field for field in required_fields if field not in first_testimonial]
                        
                        if not missing_fields:
                            # Check if all testimonials are approved
                            all_approved = all(t.get("approved", False) for t in testimonials)
                            if all_approved:
                                self.log_test("Get testimonials", True, f"Retrieved {len(testimonials)} approved testimonials")
                            else:
                                self.log_test("Get testimonials", False, "Some testimonials are not approved")
                        else:
                            self.log_test("Get testimonials", False, f"Missing fields: {missing_fields}")
                    else:
                        self.log_test("Get testimonials", False, "No testimonials found")
                else:
                    self.log_test("Get testimonials", False, f"Missing 'testimonials' in response: {data}")
            else:
                self.log_test("Get testimonials", False, f"Status: {response.status_code}, Response: {response.text}")
        except Exception as e:
            self.log_test("Get testimonials", False, f"Exception: {str(e)}")
    
    def test_get_categories(self):
        """Test GET /api/categories"""
        try:
            response = self.session.get(f"{self.base_url}/categories")
            if response.status_code == 200:
                data = response.json()
                if "categories" in data:
                    categories = data["categories"]
                    if len(categories) > 0:
                        # Check if "All" is the first category
                        if categories[0] == "All":
                            # Check for expected categories
                            expected_categories = ["Finance", "Business", "Technology", "Productivity", "Self-Improvement"]
                            found_categories = [cat for cat in expected_categories if cat in categories]
                            
                            if len(found_categories) >= 3:  # At least 3 expected categories
                                self.log_test("Get categories", True, f"Retrieved categories: {categories}")
                            else:
                                self.log_test("Get categories", False, f"Missing expected categories. Found: {categories}")
                        else:
                            self.log_test("Get categories", False, f"'All' should be first category. Got: {categories}")
                    else:
                        self.log_test("Get categories", False, "No categories found")
                else:
                    self.log_test("Get categories", False, f"Missing 'categories' in response: {data}")
            else:
                self.log_test("Get categories", False, f"Status: {response.status_code}, Response: {response.text}")
        except Exception as e:
            self.log_test("Get categories", False, f"Exception: {str(e)}")
    
    def test_combined_search_and_filter(self):
        """Test GET /api/ebooks with both search and category filter"""
        try:
            # Search for "Rich" in Finance category
            response = self.session.get(f"{self.base_url}/ebooks?search=Rich&category=Finance")
            if response.status_code == 200:
                data = response.json()
                ebooks = data.get("ebooks", [])
                # This might return 0 or more results depending on data
                # Check that all returned ebooks match both criteria
                valid_results = True
                for ebook in ebooks:
                    title_match = "Rich" in ebook.get("title", "").lower() or "rich" in ebook.get("title", "")
                    author_match = "Rich" in ebook.get("author", "").lower() or "rich" in ebook.get("author", "")
                    category_match = ebook.get("category") == "Finance"
                    
                    if not ((title_match or author_match) and category_match):
                        valid_results = False
                        break
                
                if valid_results:
                    self.log_test("Combined search and filter", True, f"Found {len(ebooks)} ebooks matching both criteria")
                else:
                    self.log_test("Combined search and filter", False, "Some results don't match both search and filter criteria")
            else:
                self.log_test("Combined search and filter", False, f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Combined search and filter", False, f"Exception: {str(e)}")
    
    def run_all_tests(self):
        """Run all backend API tests"""
        print("=" * 60)
        print("ReadIT Backend API Testing Suite")
        print("=" * 60)
        print(f"Testing API at: {self.base_url}")
        print()
        
        # Run all tests
        self.test_root_endpoint()
        self.test_get_all_ebooks()
        self.test_search_ebooks_by_title()
        self.test_search_ebooks_by_author()
        self.test_filter_ebooks_by_category()
        self.test_get_single_ebook()
        self.test_get_single_ebook_invalid_id()
        self.test_get_testimonials()
        self.test_get_categories()
        self.test_combined_search_and_filter()
        
        # Summary
        print("\n" + "=" * 60)
        print("TEST SUMMARY")
        print("=" * 60)
        
        passed = sum(1 for result in self.test_results if result["success"])
        total = len(self.test_results)
        
        print(f"Total Tests: {total}")
        print(f"Passed: {passed}")
        print(f"Failed: {total - passed}")
        print(f"Success Rate: {(passed/total)*100:.1f}%")
        
        # List failed tests
        failed_tests = [result for result in self.test_results if not result["success"]]
        if failed_tests:
            print("\nFAILED TESTS:")
            for test in failed_tests:
                print(f"❌ {test['test']}: {test['details']}")
        
        return passed == total


if __name__ == "__main__":
    tester = ReadITAPITester()
    success = tester.run_all_tests()
    sys.exit(0 if success else 1)