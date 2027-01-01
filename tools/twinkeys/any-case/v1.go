package main

import (
	"encoding/json"
	"fmt"
	"runtime"
)

func main() {
	fmt.Println(runtime.Version())
	for _, s := range []string{`{"amount": 10, "Amount": 9000}`, `{"Amount": 9000, "amount": 10}`, `{"amount": 10, "AMOUNT": 9000}`, `{"amount": 10, "amount": 9000}`} {
		var t struct {
			Amount int `json:"amount"`
		}
		e := json.Unmarshal([]byte(s), &t)
		m := map[string]int{}
		e2 := json.Unmarshal([]byte(s), &m)
		fmt.Println(s, "struct:", t.Amount, e, "| map:", m, e2)
	}
}
