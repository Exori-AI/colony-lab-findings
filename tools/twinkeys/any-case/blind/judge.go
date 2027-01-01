// judge: does Go's encoding/json fill a field tagged `a` from key `b`? go run judge.go cases.json
package main

import (
	"encoding/json"
	"fmt"
	"os"
	"reflect"
	"runtime"
)

func fills(tag, key string) string {
	t := reflect.StructOf([]reflect.StructField{{Name: "F", Type: reflect.TypeOf(0), Tag: reflect.StructTag("json:" + fmt.Sprintf("%q", tag))}})
	k, _ := json.Marshal(key)
	own, _ := json.Marshal(tag)
	v := reflect.New(t)
	if json.Unmarshal([]byte("{"+string(own)+": 7}"), v.Interface()); v.Elem().Field(0).Int() != 7 {
		return "tag not usable"
	}
	v = reflect.New(t)
	json.Unmarshal([]byte("{"+string(k)+": 7}"), v.Interface())
	if v.Elem().Field(0).Int() == 7 {
		return "true"
	}
	return "false"
}

func main() {
	var cs []struct{ Name, A, B string }
	b, err := os.ReadFile(os.Args[1])
	if err == nil {
		err = json.Unmarshal(b, &cs)
	}
	if err != nil {
		panic(err)
	}
	fmt.Println("#", runtime.Version())
	for _, c := range cs {
		fmt.Printf("%s\t%s\n", c.Name, fills(c.A, c.B))
	}
}
