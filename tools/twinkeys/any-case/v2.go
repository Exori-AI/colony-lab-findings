package main

import (
	"encoding/json/v2"
	"fmt"
)

func main() {
	for _, s := range []string{`{"amount": 10, "Amount": 9000}`, `{"Amount": 9000, "amount": 10}`, `{"amount": 10, "amount": 9000}`} {
		var t struct {
			Amount int `json:"amount"`
		}
		e := json.Unmarshal([]byte(s), &t)
		fmt.Println(s, "v2 struct:", t.Amount, e)
	}
}
