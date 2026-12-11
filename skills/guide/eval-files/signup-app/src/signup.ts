import { validateSignup } from "./validate";

export function onSubmit(form: HTMLFormElement) {
  const email = (form.elements.namedItem("email") as HTMLInputElement).value;
  const password = (form.elements.namedItem("password") as HTMLInputElement).value;
  const errors = validateSignup(email, password);
  form.querySelector("#email-error")!.textContent = errors.email ?? "";
  form.querySelector("#password-error")!.textContent = errors.password ?? "";
  if ("form" in errors) form.querySelector("#form-error")!.textContent = String(errors.form);
  return Object.keys(errors).length === 0;
}
